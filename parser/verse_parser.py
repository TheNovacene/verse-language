# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 The Novacene Ltd
# Code in this repository is licensed under the GNU Affero General Public License v3.0 only. See LICENSE-CODE.

"""Read applied .verse files into plain Python data, and check them.

This module reads and checks. It does not execute anything: a verse declares
what must hold, and a person or a separate tool decides what to do about it.

It understands the applied dialect described in spec/grammar.md, which was
written from the verses in examples/risk-cards/. It does not try to read the
canon verses, which are not meant to be machine-read.

Run it from the repository root:

    python3 parser/verse_parser.py examples/risk-cards

Only the Python standard library is used.
"""

import os
import re
import sys

RISK_LEVELS = ("low", "medium", "high")

# Stanza kinds the parser reads into structured data.
# Any other kind is kept as plain lines under "lines".
STRUCTURED_KINDS = ("metadata.required", "hazard.node", "human.checkpoint", "gate.check", "entry.names")


class VerseError(Exception):
    """A verse that breaks the grammar. The message says where and why."""

    def __init__(self, message, path="", line=0):
        self.path = path
        self.line = line
        where = path if path else "verse"
        if line:
            where += ", line " + str(line)
        super().__init__(where + ": " + message)


# ---------- Small helpers ----------

def indent_of(text):
    """How many spaces a line starts with."""
    return len(text) - len(text.lstrip(" "))


def split_options(text):
    """Turn 'a | b | c' into ['a', 'b', 'c']."""
    return [part.strip() for part in text.split("|") if part.strip()]


def strip_marker(text):
    """Split 'value [invented]' into ('value', 'invented'). No marker gives ('value', '')."""
    match = re.match(r"^(.*?)\s*\[([a-z]+)\]$", text)
    if match:
        return match.group(1), match.group(2)
    return text, ""


# ---------- Step 1: the file as a header and a list of stanzas ----------

def parse_verse(text, path=""):
    """Parse one verse. Returns a dictionary, or raises VerseError."""
    lines = text.split("\n")
    verse = {"name": "", "header": {}, "read_with": [], "stanzas": []}
    ended = False
    current = None          # the stanza being read
    last_key = ""           # the header key a continuation line belongs to

    for number, line in enumerate(lines, 1):
        stripped = line.strip()

        if ended:
            if stripped:
                raise VerseError("text after :end", path, number)
            continue

        if stripped == ":end":
            ended = True
            continue

        if stripped == "---":
            current = None
            last_key = ""
            continue

        heading = re.match(r"^\[ stanza\.(\d+) :: ([a-z.]+)(?: :: ([a-z.]+))? \]$", stripped)
        if heading:
            if not verse["name"]:
                raise VerseError("a stanza appears before the .verse line", path, number)
            current = {"number": int(heading.group(1)), "kind": heading.group(2),
                       "name": heading.group(3) or "", "line": number, "raw": []}
            verse["stanzas"].append(current)
            continue
        if stripped.startswith("[ stanza"):
            raise VerseError("stanza heading is not in the form [ stanza.N :: kind ] or [ stanza.N :: kind :: name ]", path, number)

        if current is not None:
            current["raw"].append((number, line.rstrip()))
            continue

        # Everything else is header.
        if not stripped:
            last_key = ""
            continue
        if stripped.startswith(".verse "):
            if verse["name"]:
                raise VerseError("a second .verse line", path, number)
            verse["name"] = stripped[len(".verse "):].strip()
            continue
        if stripped.startswith("~read.with~"):
            arrow = stripped.find("←")
            if arrow == -1:
                raise VerseError("~read.with~ needs ← and at least one verse name", path, number)
            verse["read_with"] = split_options(stripped[arrow + 1:])
            continue
        if line.startswith(":"):
            key, _, value = stripped[1:].partition(" ")
            if not key or not value:
                raise VerseError("header line needs a key and a value, as in ':version 0.2-example'", path, number)
            if key in verse["header"]:
                raise VerseError("header key ':" + key + "' appears twice", path, number)
            verse["header"][key] = value.strip()
            last_key = key
            continue
        if line.startswith(" ") and last_key:
            verse["header"][last_key] += " " + stripped
            continue
        raise VerseError("this line is not a header line and is not inside a stanza", path, number)

    if not verse["name"]:
        raise VerseError("no .verse line, so the verse has no name", path)
    if not ended:
        raise VerseError("no :end line", path, len(lines))
    if not verse["stanzas"]:
        raise VerseError("no stanzas", path)

    for expected, stanza in enumerate(verse["stanzas"]):
        if stanza["number"] != expected:
            raise VerseError("stanzas must be numbered 0, 1, 2 in order: found stanza." + str(stanza["number"]) +
                             " where stanza." + str(expected) + " should be", path, stanza["line"])
        raw = stanza.pop("raw")
        if stanza["kind"] == "metadata.required":
            read_metadata(stanza, raw, path)
        elif stanza["kind"] == "hazard.node":
            read_hazard(stanza, raw, path)
        elif stanza["kind"] == "human.checkpoint":
            read_checkpoint(stanza, raw, path)
        elif stanza["kind"] == "gate.check":
            read_gate(stanza, raw, path)
        elif stanza["kind"] == "entry.names":
            read_entry_names(stanza, raw, path)
        else:
            stanza["lines"] = [text.strip() for _, text in raw if text.strip()]

    if verse["stanzas"][0]["kind"] != "metadata.required":
        raise VerseError("stanza.0 must be metadata.required", path, verse["stanzas"][0]["line"])
    if verse["stanzas"][-1]["kind"] != "human.checkpoint":
        raise VerseError("the last stanza must be a human.checkpoint: nothing signs itself", path, verse["stanzas"][-1]["line"])
    return verse


# ---------- Step 2: the stanza kinds with a fixed shape ----------

def read_outcomes(raw, start, path):
    """Read the '>>' lines under a condition, starting at index start.

    Returns the outcomes and the index of the first line that is not part of them.
    An outcome is add, escalate or BLOCKING. A detail line (sets, resolve) belongs
    to the outcome above it.
    """
    outcomes = []
    index = start
    while index < len(raw):
        number, line = raw[index]
        stripped = line.strip()
        if not stripped:
            index += 1
            continue
        if stripped.startswith(">>"):
            kind, colon, text = stripped[2:].strip().partition(":")
            if kind not in ("add", "escalate", "BLOCKING") or not colon or not text.strip():
                raise VerseError("an outcome must be '>> add: …', '>> escalate: …' or '>> BLOCKING: …'", path, number)
            outcomes.append({"kind": kind, "text": text.strip(), "line": number})
            index += 1
            continue
        detail = re.match(r"^(sets|resolve) ← (.+)$", stripped)
        if detail and outcomes:
            last = outcomes[-1]
            if detail.group(1) == "resolve":
                if last["kind"] != "BLOCKING":
                    raise VerseError("'resolve ←' belongs under a BLOCKING outcome", path, number)
                last["resolve"] = detail.group(2).strip()
            else:
                if last["kind"] != "add":
                    raise VerseError("'sets ←' belongs under an add outcome", path, number)
                setting, dot, value = detail.group(2).strip().rpartition(".")
                if not dot or not setting or not value:
                    raise VerseError("'sets ←' needs setting.value, as in 'sets ← recording.off'", path, number)
                last["sets"] = {"setting": setting, "value": value}
            index += 1
            continue
        break
    for outcome in outcomes:
        if outcome["kind"] == "BLOCKING" and "resolve" not in outcome:
            raise VerseError("a BLOCKING outcome must say who clears it, with 'resolve ←' on the next line", path, outcome["line"])
        del outcome["line"]
    return outcomes, index


def read_metadata(stanza, raw, path):
    stanza["fields"] = {}
    stanza["rules"] = []
    index = 0
    while index < len(raw):
        number, line = raw[index]
        stripped = line.strip()
        index += 1
        if not stripped:
            continue
        condition = re.match(r"^if (.+):$", stripped)
        if condition:
            outcomes, index = read_outcomes(raw, index, path)
            if not outcomes:
                raise VerseError("a condition needs at least one '>>' outcome under it", path, number)
            stanza["rules"].append({"when": condition.group(1), "outcomes": outcomes})
            continue
        field = re.match(r"^([a-z.]+)\s*(←|=)\s*(.+)$", stripped)
        if not field:
            raise VerseError("a metadata line must be 'name ← [what goes here]' or 'name = value'", path, number)
        stanza["fields"][field.group(1)] = field.group(3).strip()
    if "learner.ref" not in stanza["fields"]:
        raise VerseError("metadata must have learner.ref", path, stanza["line"])


def read_hazard(stanza, raw, path):
    if not stanza["name"]:
        raise VerseError("a hazard.node needs a name: [ stanza.N :: hazard.node :: name ]", path, stanza["line"])
    stanza.update({"hazard": "", "risk": "", "who_at_risk": [], "initial_risk": "", "standard": [],
                   "rules": [], "residual_risk_expected": "", "policy_ref": None, "authority_ref": None})
    section = ""
    seen_scan = False
    index = 0
    while index < len(raw):
        number, line = raw[index]
        stripped = line.strip()
        index += 1
        if not stripped:
            continue

        if indent_of(line) == 0:
            section = ""
            if stripped == "controls.standard:":
                section = "standard"
            elif stripped == "controls.individualise:":
                section = "individualise"
            elif re.match(r"^(policy|authority)\.ref\s+← ", stripped):
                key, _, value = stripped.partition("←")
                reference, marker = strip_marker(value.strip())
                stanza[key.strip().replace(".", "_")] = {"ref": reference, "marker": marker}
            else:
                key, equals, value = stripped.partition("=")
                key, value = key.strip(), value.strip()
                if not equals or not value:
                    raise VerseError("expected 'name = value', a controls section or a reference", path, number)
                if key == "hazard":
                    stanza["hazard"] = value
                elif key == "risk":
                    stanza["risk"] = value
                elif key == "who.at.risk":
                    stanza["who_at_risk"] = split_options(value)
                elif key in ("initial.risk", "residual.risk.expected"):
                    if value not in RISK_LEVELS:
                        raise VerseError(key + " must be low, medium or high, not '" + value + "'", path, number)
                    stanza[key.replace(".", "_")] = value
                elif key == "residual.risk":
                    raise VerseError("use residual.risk.expected: a card states what it expects, and a person assesses", path, number)
                else:
                    raise VerseError("'" + key + "' is not a field of a hazard node", path, number)
            continue

        if section == "standard":
            if not stripped.startswith("→ "):
                raise VerseError("each standard control starts with →", path, number)
            stanza["standard"].append(stripped[2:].strip())
        elif section == "individualise":
            if stripped == "∑ : scan.learner.profile →":
                seen_scan = True
                continue
            condition = re.match(r"^if learner\.profile contains \[(.+)\]:$", stripped)
            if not condition or not seen_scan:
                raise VerseError("under controls.individualise, expected '∑ : scan.learner.profile →' and then "
                                 "'if learner.profile contains [entry]:'", path, number)
            outcomes, index = read_outcomes(raw, index, path)
            if not outcomes:
                raise VerseError("a condition needs at least one '>>' outcome under it", path, number)
            stanza["rules"].append({"entries": split_options(condition.group(1)), "outcomes": outcomes})
        else:
            raise VerseError("this indented line is not inside a controls section", path, number)

    for field, label in (("hazard", "hazard"), ("risk", "risk"), ("initial_risk", "initial.risk"),
                         ("residual_risk_expected", "residual.risk.expected")):
        if not stanza[field]:
            raise VerseError("hazard node '" + stanza["name"] + "' has no " + label, path, stanza["line"])
    if not stanza["standard"]:
        raise VerseError("hazard node '" + stanza["name"] + "' has no standard controls", path, stanza["line"])


def read_checkpoint(stanza, raw, path):
    stanza["who"] = ""
    stanza["confirm"] = []
    stanza["after"] = []
    for number, line in raw:
        stripped = line.strip()
        if not stripped:
            continue
        opener = re.match(r"^([a-z.]+)\.must\.confirm:$", stripped)
        if opener:
            stanza["who"] = opener.group(1)
        elif stripped.startswith("→ ") and stanza["who"]:
            stanza["confirm"].append(stripped[2:].strip())
        elif indent_of(line) == 0 and stanza["confirm"]:
            stanza["after"].append(stripped)
        else:
            raise VerseError("a checkpoint is '<role>.must.confirm:' followed by → lines", path, number)
    if not stanza["confirm"]:
        raise VerseError("a human.checkpoint must list at least one thing to confirm", path, stanza["line"])


def read_gate(stanza, raw, path):
    stanza["conditions"] = []
    stanza["on_fail"] = []
    index = 0
    opened = False
    while index < len(raw):
        number, line = raw[index]
        stripped = line.strip()
        index += 1
        if not stripped:
            continue
        if stripped.startswith("gate:"):
            opened = True
        elif stripped.startswith("→ ") and opened:
            stanza["conditions"].append({"name": stripped[2:].strip(), "resolve": "", "line": number})
        elif stripped.startswith("resolve ← ") and stanza["conditions"]:
            stanza["conditions"][-1]["resolve"] = stripped[len("resolve ← "):].strip()
        elif stripped == "if.any.gate.fails:":
            stanza["on_fail"], index = read_outcomes_without_resolve(raw, index, path)
        else:
            raise VerseError("a gate is 'gate: …' with → conditions, each with a resolve line, then 'if.any.gate.fails:'", path, number)
    if not stanza["conditions"]:
        raise VerseError("a gate.check must list at least one condition", path, stanza["line"])
    for condition in stanza["conditions"]:
        if not condition["resolve"]:
            raise VerseError("gate condition '" + condition["name"] + "' must say who confirms it, with 'resolve ←'", path, condition["line"])
        del condition["line"]
    if not stanza["on_fail"]:
        raise VerseError("a gate.check must say what happens if a gate fails", path, stanza["line"])


def read_outcomes_without_resolve(raw, start, path):
    """The gate's own block. Each condition already names who resolves it."""
    outcomes = []
    index = start
    while index < len(raw):
        number, line = raw[index]
        stripped = line.strip()
        if stripped and not stripped.startswith(">> BLOCKING:"):
            break
        if stripped:
            outcomes.append(stripped[len(">> BLOCKING:"):].strip())
        index += 1
    return outcomes, index


def read_entry_names(stanza, raw, path):
    stanza["groups"] = []
    for number, line in raw:
        stripped = line.strip()
        if not stripped:
            continue
        if indent_of(line) == 0 and stripped.endswith(":"):
            stanza["groups"].append({"group": stripped[:-1], "entries": []})
        elif stripped.startswith("→ ") and stanza["groups"]:
            name = stripped[2:].strip()
            if not re.match(r"^[a-z]+(\.[a-z]+)+$", name):
                raise VerseError("an entry name is lower-case words joined by dots, not '" + name + "'", path, number)
            stanza["groups"][-1]["entries"].append({"name": name, "meaning": ""})
        elif stanza["groups"] and stanza["groups"][-1]["entries"]:
            stanza["groups"][-1]["entries"][-1]["meaning"] = stripped
        else:
            raise VerseError("entry names are listed as 'group:' then '→ entry.name' then its meaning", path, number)
    if not stanza["groups"]:
        raise VerseError("entry.names lists no entries", path, stanza["line"])


# ---------- Step 3: a folder of verses, checked against each other ----------

def load_library(folder):
    """Parse every .verse file in a folder. Returns {verse name: verse}."""
    library = {}
    for filename in sorted(os.listdir(folder)):
        if not filename.endswith(".verse"):
            continue
        path = os.path.join(folder, filename)
        with open(path, encoding="utf-8") as handle:
            verse = parse_verse(handle.read(), path)
        if verse["name"] in library:
            raise VerseError("two verses are both named " + verse["name"], path)
        verse["file"] = filename
        library[verse["name"]] = verse
    return library


def profile_entries(library):
    """Every entry name declared by a verse of card.type profile."""
    names = []
    for verse in library.values():
        for stanza in verse["stanzas"]:
            if stanza["kind"] == "entry.names":
                for group in stanza["groups"]:
                    names += [entry["name"] for entry in group["entries"]]
    return names


def check_library(library):
    """Checks that need more than one verse. Returns a list of problems, empty if none."""
    problems = []
    declared = profile_entries(library)
    used = set()
    settings = {}

    for name, verse in library.items():
        for other in verse["read_with"]:
            if other not in library:
                problems.append(name + ": ~read.with~ names " + other + ", which is not in this folder")
        reads_profile = any(library[o]["header"].get("card.type") == "profile" for o in verse["read_with"] if o in library)
        for stanza in verse["stanzas"]:
            if stanza["kind"] != "hazard.node":
                continue
            for rule in stanza["rules"]:
                if not reads_profile:
                    problems.append(name + ", " + stanza["name"] + ": reads the learner profile but ~read.with~ names no profile verse")
                for entry in rule["entries"]:
                    used.add(entry)
                    if entry not in declared:
                        problems.append(name + ", " + stanza["name"] + ": uses the entry '" + entry + "', which no profile verse declares")
                for outcome in rule["outcomes"]:
                    if "sets" in outcome:
                        settings.setdefault(outcome["sets"]["setting"], set()).add(outcome["sets"]["value"])

    # An entry is admitted only if it changes a control in at least one card.
    for entry in declared:
        if entry not in used:
            problems.append("the entry '" + entry + "' is declared but changes no control in any card")

    # Two controls can set one setting differently. That is allowed, but only if
    # some verse declares the conflict check that sends it to a person.
    can_conflict = [setting for setting, values in settings.items() if len(values) > 1]
    has_check = any(stanza["kind"] == "conflict.check" for verse in library.values() for stanza in verse["stanzas"])
    if can_conflict and not has_check:
        problems.append("controls can disagree about " + ", ".join(sorted(can_conflict)) + ", but no verse has a conflict.check stanza")
    return problems


def main(arguments):
    if len(arguments) != 1:
        print("usage: python3 parser/verse_parser.py <folder of .verse files>")
        return 2
    try:
        library = load_library(arguments[0])
    except VerseError as error:
        print("Not valid: " + str(error))
        return 1
    for name, verse in library.items():
        hazards = [s for s in verse["stanzas"] if s["kind"] == "hazard.node"]
        print(name + " (" + verse["header"].get("card.type", "no type") + "): " + str(len(verse["stanzas"])) +
              " stanzas, " + str(len(hazards)) + " hazards")
    problems = check_library(library)
    for problem in problems:
        print("Problem: " + problem)
    print(str(len(library)) + " verses read, " + str(len(problems)) + " problems.")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
