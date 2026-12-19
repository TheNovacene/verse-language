# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (C) 2026 The Novacene Ltd
# Code in this repository is licensed under the GNU Affero General Public License v3.0 only. See LICENSE-CODE.

"""Tests for parser/verse_parser.py.

Run from the repository root:

    python3 -m unittest discover tests -v
"""

import json
import os
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "parser"))

from verse_parser import VerseError, check_library, load_library, parse_verse, profile_entries  # noqa: E402

CARDS = os.path.join(ROOT, "examples", "risk-cards")

# The smallest verse the grammar accepts. Tests below break it one way at a time.
SMALL = """:status applied_exemplar

.verse Small_Risk
:version 0.1-test
:card.type mode

---

[ stanza.0 :: metadata.required ]

learner.ref ← [reference only | no name]

---

[ stanza.1 :: hazard.node :: something.goes.wrong ]

hazard        = something goes wrong
risk          = someone is hurt
who.at.risk   = learner
initial.risk  = high

controls.standard:
  → A control that always applies

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [an.entry]:
      >> add: An extra control.
      >> BLOCKING: A condition that stops sign-off
         resolve ← A named role clears it.

residual.risk.expected = low

---

[ stanza.2 :: human.checkpoint ]

certifier.must.confirm:
  → the controls are in place

---

:end
"""


class TheTenVerses(unittest.TestCase):
    """The verses in examples/risk-cards are the grammar's reference set."""

    @classmethod
    def setUpClass(cls):
        cls.library = load_library(CARDS)
        with open(os.path.join(ROOT, "tests", "expected", "risk_cards.json"), encoding="utf-8") as handle:
            cls.expected = json.load(handle)

    def test_all_ten_are_read(self):
        self.assertEqual(len(self.library), 10)

    def test_the_library_has_no_problems(self):
        self.assertEqual(check_library(self.library), [])

    def test_profile_declares_the_same_entries_as_the_tool(self):
        self.assertEqual(profile_entries(self.library), self.expected["entries"])

    def test_gate_names_who_confirms_each_condition(self):
        gate = self.library["Admission_Gate"]["stanzas"][1]
        self.assertEqual([c["resolve"] for c in gate["conditions"]], self.expected["gate_resolves"])

    def test_every_card_says_what_the_tool_says(self):
        by_file = {verse["file"]: verse for verse in self.library.values()}
        for filename, card in self.expected["cards"].items():
            verse = by_file[filename]
            hazards = [s for s in verse["stanzas"] if s["kind"] == "hazard.node"]
            self.assertEqual(len(hazards), len(card["hazards"]), filename)
            for parsed, want in zip(hazards, card["hazards"]):
                where = filename + " / " + parsed["name"]
                self.assertEqual(parsed["hazard"], want["title"].lower(), where)
                self.assertEqual(parsed["risk"], want["could"].rstrip(".").lower(), where)
                self.assertEqual(parsed["initial_risk"], want["initial"], where)
                self.assertEqual(parsed["residual_risk_expected"], want["residual"], where)
                self.assertEqual(parsed["standard"], want["standard"], where)
                self.assertEqual(len(parsed["rules"]), len(want["rules"]), where)
                for rule, want_rule in zip(parsed["rules"], want["rules"]):
                    self.assertEqual(rule["entries"], want_rule["entries"], where)
                    got = {o["kind"]: o for o in rule["outcomes"]}
                    self.assertEqual(got.get("add", {}).get("text"), want_rule["add"], where)
                    self.assertEqual(got.get("add", {}).get("sets"), want_rule["sets"], where)
                    self.assertEqual(got.get("escalate", {}).get("text"), want_rule["escalate"], where)
                    block = got.get("BLOCKING")
                    self.assertEqual(block and {"what": block["text"], "fix": block["resolve"]}, want_rule["block"], where)
            checkpoint = verse["stanzas"][-1]
            self.assertEqual(checkpoint["confirm"][:len(card["confirm"])], card["confirm"], filename)
            rules = verse["stanzas"][0]["rules"]
            block = rules[0]["outcomes"][0] if rules else None
            self.assertEqual(block and {"what": block["text"], "fix": block["resolve"]}, card["card_block"], filename)

    def test_every_card_ends_with_a_person_assessing_the_risk(self):
        for name, verse in self.library.items():
            if any(s["kind"] == "hazard.node" for s in verse["stanzas"]):
                confirm = " ".join(verse["stanzas"][-1]["confirm"])
                self.assertIn("controls.verified", confirm, name)
                self.assertIn("residual.risk.assessed", confirm, name)


class MalformedVerses(unittest.TestCase):
    """Each test changes one thing in SMALL and expects a clear refusal."""

    def refuses(self, text, words):
        with self.assertRaises(VerseError) as caught:
            parse_verse(text, "test.verse")
        self.assertIn(words, str(caught.exception))

    def test_the_small_verse_is_valid(self):
        verse = parse_verse(SMALL)
        self.assertEqual(verse["name"], "Small_Risk")
        self.assertEqual(verse["stanzas"][1]["rules"][0]["entries"], ["an.entry"])

    def test_no_end(self):
        self.refuses(SMALL.replace(":end\n", ""), "no :end line")

    def test_no_name(self):
        self.refuses(SMALL.replace(".verse Small_Risk\n", ""), "before the .verse line")

    def test_stanzas_out_of_order(self):
        self.refuses(SMALL.replace("stanza.2", "stanza.5"), "numbered 0, 1, 2 in order")

    def test_block_without_resolve(self):
        self.refuses(SMALL.replace("         resolve ← A named role clears it.\n", ""), "must say who clears it")

    def test_unknown_risk_level(self):
        self.refuses(SMALL.replace("initial.risk  = high", "initial.risk  = severe"), "low, medium or high")

    def test_residual_risk_cannot_certify_itself(self):
        self.refuses(SMALL.replace("residual.risk.expected = low", "residual.risk = low"), "use residual.risk.expected")

    def test_hazard_without_standard_controls(self):
        self.refuses(SMALL.replace("controls.standard:\n  → A control that always applies\n", ""), "no standard controls")

    def test_unknown_outcome(self):
        self.refuses(SMALL.replace(">> add:", ">> ignore:"), "an outcome must be")

    def test_no_human_checkpoint(self):
        text = SMALL.replace("[ stanza.2 :: human.checkpoint ]\n\ncertifier.must.confirm:\n  → the controls are in place\n\n---\n\n", "")
        self.refuses(text, "last stanza must be a human.checkpoint")

    def test_text_after_end(self):
        self.refuses(SMALL + "more\n", "text after :end")

    def test_error_names_the_line(self):
        with self.assertRaises(VerseError) as caught:
            parse_verse(SMALL.replace("initial.risk  = high", "initial.risk  = severe"), "test.verse")
        self.assertEqual(caught.exception.line, 20)


class TheLanguageReference(unittest.TestCase):
    """An example the reference says the parser reads must really be read."""

    def test_the_checked_example_parses(self):
        with open(os.path.join(ROOT, "docs", "language-reference.md"), encoding="utf-8") as handle:
            text = handle.read()
        marker = "<!-- parser-checked -->\n```verse\n"
        self.assertEqual(text.count(marker), 1)
        example = text.split(marker)[1].split("\n```")[0] + "\n"
        self.assertEqual(parse_verse(example)["name"], "First_Risk")


class LibraryChecks(unittest.TestCase):
    def test_an_entry_nobody_declared_is_a_problem(self):
        library = {"Small_Risk": parse_verse(SMALL)}
        problems = check_library(library)
        self.assertTrue(any("no profile verse declares" in p for p in problems))

    def test_reading_a_missing_verse_is_a_problem(self):
        text = SMALL.replace(":card.type mode\n", ":card.type mode\n\n~read.with~ ← Missing_Verse\n")
        problems = check_library({"Small_Risk": parse_verse(text)})
        self.assertTrue(any("Missing_Verse" in p for p in problems))


if __name__ == "__main__":
    unittest.main()
