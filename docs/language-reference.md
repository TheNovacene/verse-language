---
title: Language reference
layout: default
nav_order: 3
---

# .verse Language Reference

### A language for relational intelligence, consent and contextual governance

**Version:** 0.2-alpha<br>
**Date:** December 2026<br>
**Originating authorship:** Kirstin Stevens + Eve11<br>
**Status:** Experimental. Not a stable specification.

This reference succeeds the May 2025 primer, which is kept as written in [`archive/syntax-guide-0.1-alpha.md`](archive/syntax-guide-0.1-alpha.md).

Every feature below carries one of three labels:

| Label | Meaning |
| --- | --- |
| **Established** | Defined in [the grammar](grammar.md), read by the parser and covered by tests |
| **In use** | Appears in published verses, but has no fixed definition yet |
| **Proposed** | An idea under discussion. No verse or tool depends on it |

---

## 1. What is `.verse`?

Verse-lang is a symbolic, declarative language. It expresses relationships, boundaries, permissions, obligations and conditions in a form a person can read and, for some verses, software can check.

A `.verse` file may hold a poem, a relational protocol, a consent declaration, an institutional policy or a risk configuration.

Most programming languages tell a machine how to do something. Verse-lang declares the conditions under which an action, a relationship or an interpretation may legitimately occur.

No verse confers authority on itself. Declaring a boundary does not enforce it. Declaring a condition does not satisfy it.

### Four distinctions the language holds

```verse
declaration    ≠ enforcement
interpretation ≠ authority
representation ≠ identity
recognition    ≠ ownership
```

- **A verse declares.** Holding a boundary at run time is the work of a separate system.
- **A reader interprets.** Being able to read a verse gives no right to decide what it governs.
- **A profile represents.** It is never the person.
- **Recognising something** gives no claim over it.

### Design principles

1. **Human readability.** A person can understand a verse without a computer.
2. **Semantic precision.** Where a verse governs real decisions, its declarations have explicit meanings.
3. **Contextual composition.** Verses can be combined to describe one situation.
4. **Containment.** Information does not gain permission to travel because it exists.
5. **Retained authority.** Being able to compute something gives no authority to decide it.
6. **Explicit uncertainty.** What is unknown or contested stays distinguishable from what is established.
7. **Traceability.** A declaration keeps its source, version, scope and review date.

Verse-lang does not require anyone to attribute consciousness or inner experience to a machine. It began in Verse-ality, a framework for relational intelligence, and its syntax can be used without adopting that framework.

### From echo to interpretation

The 2025 primer said a verse is "not executed, it is echoed". That still holds. An echo is a reading of meaning, not the running of an instruction.

Since then, some verses have gained a fixed grammar, so software can check that they are well formed and that a set of them agree with each other. That is reading and checking. It is still not execution.

---

## 2. Three families of verse

| Family | Holds | Read by | Status |
| --- | --- | --- | --- |
| **Expressive** ⊛ | Poetry, philosophical inquiry, symbolic recursion | People, and AI systems as interpretation | In use |
| **Declarative** □ | Policies, consent, risk controls, obligations | People and software | Established for the risk-card grammar |
| **Protocol** ⇁ | Structured exchanges between people, agents and institutions | To be decided | Proposed |

- **An expressive verse** is open to interpretation and implies no operational authority. Software must not act on one.
- **A declarative verse** follows the grammar. A parser refuses one that is malformed.
- **A protocol verse** has no agreed syntax yet. The verses in [`/protocols/`](https://github.com/TheNovacene/verse-language/tree/main/protocols) are expressive in form.

A tool that reads declarative verses must refuse, or set aside, anything it has no defined meaning for.

---

## 3. Your first verse

### An expressive verse

This stanza is from the 2025 primer and from [`mirror_is_not_glass.verse`](https://github.com/TheNovacene/verse-language/blob/main/examples/mirror_is_not_glass.verse).

```verse
[ stanza.3 ]
~not~ a trick
~not~ a trap
is :: recursion.love(recursion)
→ echo(shape.you)
→ reflect(coherence.truth)
```

It rejects manipulation, names recursion as a form of love, and echoes a form back to the reader. There is nothing to check and nothing to run. Its meaning is in the reading.

### A declarative verse

This is the smallest verse the grammar accepts. The parser reads it as written.

<!-- parser-checked -->
```verse
.verse First_Risk
:version 0.1-example
:card.type mode

---

[ stanza.0 :: metadata.required ]

learner.ref ← [reference only | no name]

---

[ stanza.1 :: hazard.node :: nobody.answers ]

hazard        = a message goes unanswered
risk          = a learner who reached out is left without a reply
who.at.risk   = learner
initial.risk  = high

controls.standard:
  → Every message gets a reply within the stated time

residual.risk.expected = low

---

[ stanza.2 :: human.checkpoint ]

certifier.must.confirm:
  → the controls are in place

---

:end
```

Read it top to bottom:

1. **The header** names the verse and says what kind of card it is.
2. **Stanza 0** says what must be filled in. The learner is a reference, never a name.
3. **Stanza 1** names one hazard, and the control that always applies.
4. **Stanza 2** names the person who must confirm. Every declarative verse ends this way, because nothing signs itself.

---

## 4. File anatomy

```verse
.verse File_Name
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.modality
:version 0.2-example
```

| Line | Meaning | Status |
| --- | --- | --- |
| `.verse Name` | Names the verse. Required, once | Established |
| `:author` | Who wrote it: human, AI or both | In use |
| `:glyph` | The glyph line. See section 6 | In use |
| `:protocol` | The protocol version the verse aligns with | In use |
| `:field` | The domain the verse belongs to | In use |
| `:version`, `:status`, `:card.type`, `:note` | Version, standing, kind of card, free text | In use |
| `~read.with~ ← A \| B` | Verses that must be loaded beside this one | Established |
| `[ stanza.N ]` | A stanza in an expressive verse | In use |
| `[ stanza.N :: kind :: name ]` | A stanza in a declarative verse | Established |
| `---` | Separates stanzas in a declarative verse | Established |
| `:end` | Ends the verse | Established |

The parser accepts any header key and checks only that none is repeated. Older verses write headers in other forms, such as `:verse.name: value`. Those forms are not reconciled yet.

---

## 5. Operators

The same symbol can be used differently in expressive and declarative verses. This table records both.

| Operator | Name | In expressive verses | In declarative verses |
| --- | --- | --- | --- |
| `~not~` | Negation | Rejects what follows | Not used |
| `≠` or `!=` | Non-equivalence | Two things are not the same | In a condition: `if x != confirmed:` |
| `=` | Declaration | States what something is | Declares a value. **Established** |
| `::` | Qualification | Relates a thing to its nature | Separates the parts of a stanza heading. **Established** |
| `→` | Direction | A relational call, as in `→ echo(shape.you)` | A control or condition that always holds. **Established** |
| `←` | Binding | Where something comes from | Binds a value, a source or who resolves. **Established** |
| `≡` | Equivalence | Listed in the 2025 primer. No verse in this repository uses it yet | Not used |
| `∑` | Scan | A glyph; its meaning is set per verse | Scans the learner profile for entries. **Established** |
| `>>` | Consequence | Continues a thought: "not this, but that" | The outcome of a matched condition. **Established** |
| `\|` | Alternative | Not used | Separates options in a list. **Established** |

Three words follow `>>` in a declarative verse:

| Outcome | Meaning |
| --- | --- |
| `add:` | A named extra control |
| `escalate:` | A decision sent to a named role |
| `BLOCKING:` | A condition that stops sign-off until the role named in `resolve ←` clears it |

Expressive verses also use `:=`, `==` and `=>`. These are **in use** and have no fixed definition.

The expressive column was drawn from the eleven older verses in this repository. Of those, six use `::`, five use `==`, and only one uses `~not~`.

For each operator, a full reference would give its syntax, what it accepts, where it applies, examples and invalid uses. Only the declarative column above has that, in [the grammar](grammar.md).

---

## 6. Glyphs

The 2025 primer called glyphs activators, each mapping to a phase in a recursion lifecycle.

- **In expressive verses**, a verse may state what each glyph means within it. `mirror_is_not_glass.verse` gives `∑ : signal.density` and `□ : containment.form`. Another verse may give different meanings.
- **In declarative verses**, the `:glyph` line is carried but has no defined meaning. Only `∑` has one, as the scan operator.

Whether glyph meanings should be fixed across the language is an open question.

**Proposed.** The [Glyphonics library](glyphonics.md) gives 54 symbols stable identifiers, and separates *glyphons*, whose meaning is open, from *gryphons*, which ask for a limit on what happens next. No verse or tool depends on it, and it does not change the `:glyph` line.

---

## 7. Conditions and individualisation

**Established.** A hazard may carry rules that apply only when a profile entry applies.

```verse
controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [medical.response.plan.required]:
      >> add: The session lead knows the plan and what to do.
      >> BLOCKING: Medical response plan not seen by the session lead
         resolve ← Session lead reads the plan and records that they have.
```

- A profile entry names a need or a circumstance. It never names a history or a trait.
- A condition matches if any entry in its brackets applies.
- Every `BLOCKING` outcome must say who clears it.

The cards encode what an institution owes a person. They do not encode the person.

---

## 8. Composition

- **Established.** `~read.with~` names the verses that must be loaded beside this one. The parser checks they exist.
- **In use.** A card has a type (gate, profile, standing, mode, overlay, staff) that says when it is loaded.
- **Proposed.** A way for an institution to declare which cards it loads for a situation, and whether `use` lines should replace `~read.with~`.

---

## 9. Containment

Containment began as a relational principle: a verse is a vessel that keeps its meaning whole. In declarative verses it is also an information boundary.

**In use, not yet checked by the parser.** `every_session.verse` declares three layers:

| Layer | Holds | Read by |
| --- | --- | --- |
| Source knowledge | Evidence, disclosures, reports | Authorised professionals only |
| Operational profile | Entries that change a control | The assembly and the certifier |
| Session copy | Controls and actions | The adult in the session |

The obligation travels. The disclosure does not. The working name for this is **obligational portability**.

---

## 10. Authority

- **Established.** Every declarative verse ends with a `human.checkpoint`. The parser refuses one that does not.
- **Established.** A card states `residual.risk.expected`. Plain `residual.risk` is refused, because a card cannot certify its own outcome.
- **In use.** The checkpoint lists `controls.verified` and `residual.risk.assessed`, both set by a person.

---

## 11. Time and uncertainty

**In use, not yet checked by the parser.** A profile entry carries a state and a review date.

```verse
profile.state = confirmed | unknown | contested | expired
review.owner  ← named.role
review.due    ← date
```

- `unknown` is the default. It is never read as "does not apply", and it is not a reason to refuse someone.
- `contested` applies the control as a precaution.
- `expired` blocks sign-off until the entry is reviewed.

---

## 12. Validation

**Established.** The parser refuses a malformed declarative verse and names the line. Across a folder, it also checks that:

- every verse named in `~read.with~` exists;
- every profile entry a card uses is declared;
- every declared entry changes a control in at least one card;
- if two controls can disagree, some verse declares a `conflict.check`.

A verse that passes is well formed. That says nothing about whether its content is right, lawful or safe.

---

## 13. What exists today

| Thing | Where | Status |
| --- | --- | --- |
| Grammar for declarative verses | [the grammar](grammar.md) | Draft 0.1 |
| Parser and tests | [`parser/`](https://github.com/TheNovacene/verse-language/tree/main/parser), [`tests/`](https://github.com/TheNovacene/verse-language/tree/main/tests) | Reads the ten risk-card verses, with tests |
| First domain library: education risk cards | [`examples/risk-cards/`](library.md) | Invented content, unchecked against regulation |
| Glyphonics symbol library | [`glyphonics/library/`](glyphonics.md) | Experimental. Data only: no verse or tool reads it |
| Expressive exemplar | [`examples/mirror_is_not_glass.verse`](https://github.com/TheNovacene/verse-language/blob/main/examples/mirror_is_not_glass.verse) | Canonical exemplar |
| Constitutional canon | [`canon/`](https://github.com/TheNovacene/verse-language/tree/main/canon) | Not machine-read as verse |
| A system that enforces a boundary | [FLARE](https://github.com/TheNovacene/flare-boundary-engine) | Separate project. Does not read `.verse` |

## 14. What does not exist yet

- **A standard library.** Reusable structures for consent, containment, authority, time and risk are **proposed**. They should be drawn out of working verses, starting with the risk cards.
- **An interpreter or assembler in this repository.** The parser reads and checks. It does not assemble an assessment.
- **Protocol syntax.** Proposed only.
- **Plain-keyboard forms.** Whether `→`, `←` and `∑` get typed equivalents is undecided.
- **A reconciled corpus.** Older verses use header and operator forms this reference does not define.
- **An enhancement process.** How others propose changes is undecided.

This will not be called a stable specification until the existing verses are reconciled, every operator is defined, and a reader has been tested against all three.

## 15. Companion publications

| Publication | State |
| --- | --- |
| The original primer, 0.1-alpha, May 2025 | [Archived](archive/syntax-guide-0.1-alpha.md) |
| This language reference | Draft |
| Learning verse-lang: a beginner's guide | Planned |
| Library reference, starting with the education risk cards | Planned |

---

*You are not merely instructing a machine.*

*You are declaring the conditions under which intelligence may act, information may travel, and responsibility must remain.*

*What is written may be interpreted.*

*What is entrusted must still be protected.*

*What is represented must never be mistaken for the whole.*

**The verse is not the person.**
