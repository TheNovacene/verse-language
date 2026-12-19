---
title: Grammar
layout: default
nav_order: 4
---

# Grammar of the applied dialect

**Status: draft 0.1.** This describes the `.verse` files in [`examples/risk-cards/`](https://github.com/TheNovacene/verse-language/tree/main/examples/risk-cards) and nothing else. It was written from those ten verses, and [`parser/verse_parser.py`](https://github.com/TheNovacene/verse-language/blob/main/parser/verse_parser.py) reads all ten against it.

## What this covers

- **The applied dialect only.** These are verses that a tool may read, such as the risk cards. The canon verses are not covered and are not meant to be machine-read.
- **Reading and checking only.** A parser turns a verse into data and refuses a malformed one. Nothing here executes a verse. A verse declares what must hold, and a person or a separate tool decides what to do about it.
- **Form, not truth.** A verse that passes is well formed. That says nothing about whether its content is right, lawful or safe.

## A file

A file holds one verse. It has a header, then stanzas separated by `---`, then `:end`.

```verse
:status applied_exemplar

.verse Live_One_To_One_Risk
:version 0.2-example
:card.type mode

:note A note can run over several lines.
      Continuation lines are indented.

~read.with~ ← Every_Session_Risk | Learner_Profile

---

[ stanza.0 :: metadata.required ]
…
---

:end
```

| Line | Rule |
| --- | --- |
| `.verse Name` | Required, once. The name is how other verses refer to this one. |
| `:key value` | A header field. A key may appear once. Indented lines under it continue its value. |
| `~read.with~ ← A \| B` | Optional. The verses that must be loaded beside this one. |
| `---` | Ends the header or a stanza. |
| `:end` | Required. Nothing may follow it. |

The parser reads any header key. The risk cards use `:status`, `:author`, `:glyph`, `:protocol`, `:field`, `:version`, `:card.type` and `:note`.

## Stanzas

```verse
[ stanza.N :: kind ]
[ stanza.N :: kind :: name ]
```

- Stanzas are numbered 0, 1, 2 in order, with none skipped.
- `stanza.0` is always `metadata.required`.
- The last stanza is always a `human.checkpoint`. Nothing signs itself.

Five kinds have a fixed shape, set out below. Any other kind is kept by the parser as plain lines and not checked.

### `metadata.required`

```verse
learner.ref        ← [reference only | no name]
assessment.status  = draft

if visitor.checks != confirmed:
  >> BLOCKING: Visitor's checks not confirmed
     resolve ← Office confirms the checks and records the date.
```

- Each line is `name ← [what goes here]` or `name = value`.
- `learner.ref` is required.
- A condition, `if …:`, may follow, with outcomes under it.

### `hazard.node`

A hazard node needs a name in its heading.

```verse
[ stanza.1 :: hazard.node :: adult.and.learner.alone ]

hazard        = adult and learner alone in a call
risk          = harm goes unseen
who.at.risk   = learner | adult
initial.risk  = high

controls.standard:
  → A second adult can enter any room without notice

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [interaction.safeguards.required]:
      >> add: Every one-to-one session is recorded.
         sets ← recording.on
      >> escalate: Safeguarding lead agrees the arrangement.
      >> BLOCKING: One-to-one visibility arrangement not agreed
         resolve ← Safeguarding lead agrees the arrangement and records it.

residual.risk.expected = low
policy.ref    ← online.safeguarding.policy §4 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

| Part | Rule |
| --- | --- |
| `hazard`, `risk` | Required. |
| `who.at.risk` | One or more, separated by `\|`. |
| `initial.risk`, `residual.risk.expected` | Required. `low`, `medium` or `high`. |
| `residual.risk` | Refused. A card states what it expects; a person assesses. |
| `controls.standard:` | Required, with at least one `→` line. |
| `controls.individualise:` | Optional. Opens with `∑ : scan.learner.profile →`, then one or more conditions. |
| `if learner.profile contains [a \| b]:` | Matches if any listed entry applies. Needs at least one outcome. |
| `policy.ref`, `authority.ref` | Optional. A trailing `[word]` is a marker, such as `[invented]`. |

### Outcomes

An outcome is what a matched condition produces.

| Outcome | Meaning | Detail line |
| --- | --- | --- |
| `>> add: text` | A named extra control | Optional `sets ← setting.value` |
| `>> escalate: text` | A decision sent to a named role | None |
| `>> BLOCKING: text` | A condition that stops sign-off | Required `resolve ← who clears it` |

`sets ←` declares the setting a control fixes. Two controls that set one setting to different values can conflict.

### `human.checkpoint`

```verse
certifier.must.confirm:
  → The visibility arrangement for one-to-one sessions is in place
  → controls.verified ← checked as in place, not only listed

assessment.status = signed ← only after every line above
```

- It opens with `<role>.must.confirm:` and lists at least one `→` line.
- Unindented lines after the list are kept as they are.

### `gate.check`

```verse
gate: each must be confirmed before any session is assessed:
  → referral.information.verified
      resolve ← Office confirms the referral details with the referrer.

if.any.gate.fails:
  >> BLOCKING: no session card is loaded for this learner
```

- At least one condition, and each must have a `resolve ←` line.
- `if.any.gate.fails:` is required, with at least one `>> BLOCKING:` line.

### `entry.names`

```verse
safeguards:
  → interaction.safeguards.required
      needs extra safeguards around one-to-one contact
```

- A group name ending in `:`, then entries.
- An entry name is lower-case words joined by dots. The line under it is its meaning.

## Checks across a folder

The parser also checks a folder of verses against each other.

- Every verse named in `~read.with~` is in the folder.
- A card with profile conditions names a profile verse in `~read.with~`.
- Every entry a card uses is declared by a profile verse.
- Every declared entry changes a control in at least one card.
- If two controls can set one setting differently, some verse has a `conflict.check` stanza.

## Not yet in the grammar

These appear in the ten verses but are read as plain lines, with no checking:

- `profile.state`, `conflict.check` and `disclosure.boundary` in `every_session.verse`.
- `profile.entry` and `entry.admission` in `learner_profile.verse`.

Open questions, each of which should be decided before the grammar grows:

- **Plain-keyboard forms.** Whether `→`, `←`, `∑` and `>>` get typed equivalents such as `->` and `<-`.
- **Imports.** Whether `~read.with~` stays, or a `use` line replaces it.
- **Composition.** How a provision states which cards it loads for a session.
- **Controlled values.** Whether `:card.type`, `:status` and `who.at.risk` take a fixed list.
- **Glyphs.** What `:glyph` means in the applied dialect, if anything.

## Using the parser

```bash
python3 parser/verse_parser.py examples/risk-cards
```

```bash
python3 -m unittest discover tests -v
```

The tests check three things: the ten verses parse with no problems, the parsed cards say the same as the card data in [`tests/expected/risk_cards.json`](https://github.com/TheNovacene/verse-language/blob/main/tests/expected/risk_cards.json), and malformed verses are refused with a message that names the line.

## Licence

This grammar and the verses are content, under the repository's CC BY-NC-SA 4.0 licence ([`LICENSE.verse`](https://github.com/TheNovacene/verse-language/blob/main/LICENSE.verse)). The parser and tests are code, under AGPL-3.0-only ([`LICENSE-CODE`](https://github.com/TheNovacene/verse-language/blob/main/LICENSE-CODE)).
