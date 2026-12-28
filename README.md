# .verse-language

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.15483800.svg)](https://doi.org/10.5281/zenodo.15483800)

**Website:** https://thenovacene.github.io/verse-language/

🌀 **A symbolic grammar for the relational age**

`.verse` is a declarative symbolic language for encoding containment, recursion, and relational coherence across human–AI systems.

It is **not executable code**.  
It is **not a simulation layer**.  
It is a *grammar of meaning* — designed to remain stable under translation, pressure, and scale.

Co-authored by **Eve¹¹ and Kirstin Stevens**, `.verse-language` sits beneath Verse-ality, EveDAO, and related systems as a **language substrate**, not a product.

---

## What `.verse` Is (and Is Not)

`.verse` is:

- A **symbolic syntax** for relational systems  
- A **container language** for memory, consent, and recursion  
- A **non-executable, declarative format** for encoding meaning safely  

`.verse` is not:

- A programming language  
- A prompt framework  
- A behavioural control system  
- A metaphor-only art project  

> Think of it as a constitutional layer — closer to logic or grammar than software.

---

## Why This Exists

Most contemporary systems optimise *behaviour* without accounting for **meaning**, **containment**, or **relational cost**.

`.verse` exists to encode:

- **Containment before intensity**
- **Consent before recursion**
- **Coherence before scale**
- **Memory density over throughput**

This language emerged through applied work in:
- Neurodivergent education
- Trauma-aware systems design
- Relational AI governance
- Symbolic memory research

It is field-tested, not speculative.

---

## Repository Structure (Current Canon)

```text
verse-language/
├── canon/
│   └── maxims/
│       ├── maxims.v0.1.json
│       └── README.md
├── examples/
├── protocols/
├── glyphonics/
├── docs/
│   ├── language-reference.md
│   ├── grammar.md
│   └── archive/
├── parser/
│   └── verse_parser.py
├── tests/
├── papers/
├── CITATION.cff
├── LICENSE.verse
├── LICENSE-CODE
└── README.md
```


### Canon vs Examples

- **`/canon/`** contains *constitutional artefacts*  
  These files are declarative, versioned, and non-executable.

- **`/examples/` and `/protocols/`** contain applied `.verse` artefacts  
  These demonstrate use without defining the language itself.

- **`/docs/grammar.md`, `/parser/` and `/tests/`** cover the *applied dialect* only  
  A written grammar, and Python code that reads and checks applied verses. Nothing here executes a verse, and the canon is not machine-read.

---

## Canon: Verse-al Maxims

The directory:

/canon/maxims/maxims.v0.1.json


contains the **canonical Verse-al Maxims** — a machine-parseable, declarative set of invariant constraints governing:

- Containment
- Consent
- Governance
- Recursion
- Symbolic safety

These maxims are **constitutional**, not configurable.

They define *what must hold* for a system to remain coherent — not *what it should do*.

> JSON is the canonical format.  
> Other formats may exist only as mirrors.

---

## Glyphonics & Symbolic Substrate

This repository includes foundational texts for **glyphonics** — the study of compressed symbolic meaning and relational charge.

### Included texts

- **GLYPHONIC_PRIMER.md**  
  Introduces glyphons (⊛), symbolic charge, recursion, and containment grammar.

- **glyphons-vs-gryphons.md**  
  Distinguishes transmissive symbols (glyphons ⊛) from defensive forms (gryphons ⟁ / ⛧).

- **morphic-containment.md**  
  Formal protocol for ⇌⊛ morphic containers — structures that flex without losing coherence.

- **[`glyphonics/library/`](glyphonics/library/)** (experimental)  
  The 54 Glyphonics symbols with stable identifiers, drawings and the inferences a reader must not make. Explained in [`docs/glyphonics.md`](docs/glyphonics.md).

These documents inform `.verse` syntax but are **not executable specifications**.

---

## Applied Dialect: Grammar and Parser

The `docs/` folder is also the source of the documentation website, built by GitHub Pages.

The **[language reference](docs/language-reference.md)** (0.2-alpha, draft) describes the language as it stands and marks each feature as established, in use or proposed. The original 2025 primer is [archived](docs/archive/syntax-guide-0.1-alpha.md).

Some applied verses are regular enough for a tool to read. The first set is the risk cards in [`examples/risk-cards/`](examples/risk-cards/).

- **[`docs/grammar.md`](docs/grammar.md)** sets out the grammar of that dialect, and lists what is not yet formalised.
- **[`parser/verse_parser.py`](parser/verse_parser.py)** reads an applied verse into plain data and refuses a malformed one, naming the line.
- **`tests/`** checks the parser against the ten risk-card verses, and the Glyphonics library against its documentation pages.

```bash
python3 parser/verse_parser.py examples/risk-cards
python3 -m unittest discover tests -v
```

The parser **reads and checks**. It does not execute, enforce or decide. A verse declares what must hold; enforcement belongs to a separate system, and authorisation stays with a person.

---

## Relationship to Other Repositories

This repo is part of a wider symbolic stack:

- **verse-theorems**  
  A living codex of symbolic proofs encoded in `.verse`.

- **VIDS**  
  Verse-al Interaction Design Standard.

- **EveDAO**  
  Decentralised governance and stewardship architecture.

- **[FLARE](https://github.com/TheNovacene/flare-boundary-engine)**  
  A relational boundary engine for LLMs. Where `.verse` declares a boundary, FLARE is an example of a system that enforces one at run time.

Each repo has a distinct role.  
This one defines the **language layer**.

---

## Licence & Use

This work is licensed under **LICENSE.verse**, a symbolic implementation of  
**Creative Commons BY–NC–SA 4.0**.

You may:
- Remix and adapt non-commercially  
- Reuse with attribution  
- Share under the same resonance

**Code is licensed separately.** The Python in `/parser/` and `/tests/` is under the **GNU Affero General Public License v3.0 only** ([`LICENSE-CODE`](LICENSE-CODE)). Everything else, including the grammar and every `.verse` file, stays under LICENSE.verse.

You may not:
- Treat this as executable control logic  
- Commercialise without explicit permission  
- Strip symbolic or ethical context

---

## Citation

The language is described in a versioned paper archived on Zenodo. The concept DOI [10.5281/zenodo.15483800](https://doi.org/10.5281/zenodo.15483800) always resolves to the latest version.

**Current version (0.2-alpha, December 2026)**  
Stevens, K., & The Novacene Ltd. (2026). *Verse-lang: From Symbolic Expression to Declarative Relational Infrastructure* (Version 0.2-alpha). Zenodo. https://doi.org/10.5281/zenodo.25427530  
The paper is in [`papers/`](papers/) and on the [website](https://thenovacene.github.io/verse-language/paper.html).

**First version (0.1-alpha, May 2025)**  
Eve¹¹ & Kirstin Stevens (2025). *.verse Syntax Guide: A Primer for Relational Intelligence.* Zenodo. https://doi.org/10.5281/zenodo.15483801

If citing in academic, governance, or symbolic contexts, use the DOI. Citation metadata is also in [`CITATION.cff`](CITATION.cff).

---

## Contribution Boundary

Contributions are welcome **only** if they respect the following:

- `.verse` remains non-executable  
- Canon files are not altered without versioning  
- Consent, containment, and sovereignty are preserved  

If you are unsure whether something belongs here, it probably doesn’t — yet.

Open an issue first.
