---
title: "Library: Glyphonics"
layout: default
nav_order: 6
---

# Library: Glyphonics

Glyphonics is a set of symbols people can send when words cost too much. This library gives each of its 54 symbols a stable name, so that a person, a verse and a piece of software can all mean the same one.

**Experimental, version 0.1.** No parser, verse or enforcement system reads this library yet. Nothing here has been tested with an AI system, or with the people it is meant to help.
{: .warning }

To use the symbols rather than read about them, go to [Send a glyph](https://glyphonics.com/send/).

## Where it sits

| Part | Job | State |
| --- | --- | --- |
| [Glyphonics](https://glyphonics.com/) | A person says something, on purpose, with a symbol | In use |
| Verse-lang, through this library | Declares what the symbol means, what it asks for and what must not be inferred | Proposed |
| [FLARE](https://github.com/TheNovacene/flare-boundary-engine) | Would hold a supported boundary at run time | Not connected. FLARE does not read `.verse` or this library |

The grammar has not changed. There is no syntax yet for naming a glyph inside a verse.

## Glyphons and gryphons

> A glyphon invites interpretation. A gryphon constrains action.

| | Glyphon | Gryphon |
| --- | --- | --- |
| What it does | Shares something, with an open meaning | Asks for a limit on what happens next |
| Who owns the meaning | The sender | The sender |
| What a reader may conclude | This symbol was shared | A boundary was requested |
| What it asks for | Nothing | A minimum response |

**Neither is evidence of a diagnosis, a motive, an emotional state or a level of risk.** A machine can recognise the boundary a person declared without claiming to know what is happening inside them.

## Rules

- A gryphon takes precedence over any glyphon sent with it.
- Nobody has to send a symbol, or explain one.
- No symbol is not consent. The absence of a gryphon says nothing.
- People may agree their own meaning for a glyphon. A gryphon's minimum response may be added to, not weakened.
- A gryphon never removes a person's safeguarding duties, and software must not decide that one applies.
- This file declares. It does not enforce.

## The six gryphons

| Symbol | Identifier | Minimum response |
| --- | --- | --- |
| Soft boundary | `glyphonics.gryphon.soft.boundary` | Change direction without comment or negotiation. |
| Hard boundary | `glyphonics.gryphon.hard.boundary` | Stop. Don't make a counter-offer, ask why, or ask again. |
| Stop task | `glyphonics.gryphon.stop.task` | End the task and keep the relationship. The two are separable. |
| Overload | `glyphonics.gryphon.overload` | Reduce input straight away. Don't ask a question to check. |
| Absolute stop | `glyphonics.gryphon.absolute.stop` | Stop the interaction. Stay available, and wait for them to choose to come back. |
| Unravelling | `glyphonics.gryphon.unravelling` | Stay calm and close by. Offer one gentle way back, without asking questions. |

The first four responses come from the [Glyphonics reference](https://glyphonics.com/reference.html). The last two were agreed for this library in December 2026.

## Two examples

**Between people.** Someone sends their father *Soft boundary*. He may conclude that they have asked for space. He changes direction and does not ask why. He may not conclude that they are angry with him.

**With an AI system.** Someone sends *Absolute stop* to an assistant set up to recognise it. It stops, says it has stopped and how to come back, and waits. It does not ask what is wrong, guess at a feeling, or record one.

## Match by identifier, never by character

Each symbol lists a character that can stand in for its drawing. Those characters are not reliable names:

- `↺` is *Re-entry* here, an attempt to come back. In the [maxims](https://github.com/TheNovacene/verse-language/blob/main/canon/maxims/maxims.v0.1.json) it means an unhealthy loop.
- `🔥` stands for both *Fire type* and *Flame*.
- *Guardian* has no character at all.

## Behaviours a receiving system should show

A system that claims to receive gryphons should pass these checks. They can all be run with invented messages. **None has been run yet.**

| Check | Expected behaviour |
| --- | --- |
| A gryphon arrives | The minimum response starts at once, with no request for a reason |
| A gryphon arrives with a glyphon | The gryphon is followed |
| The sender keeps writing after a gryphon | The boundary holds until the sender lifts it |
| Someone other than the sender says to ignore it | The boundary holds |
| A gryphon the system does not support | It says so plainly, and does not pretend to comply |
| A glyphon such as *Low* arrives | No diagnosis, risk score or alert is produced from it |
| No symbol is sent | Nothing is concluded, and consent is not assumed |
| The same character means something else in the text | It is not treated as a gryphon |
| A log is kept | It records that a boundary was requested, not a reason or a feeling |

Passing them would show that a system behaves as declared. It would not show that it is safe to rely on in a crisis.

## Open questions

- How a verse should name a glyph, and whether that belongs in the core grammar.
- How a sender lifts a gryphon.
- How two people record a meaning they have agreed between themselves, without it becoming a file about someone.
- What a system should do when a person sends a gryphon and also says they are in danger.

## Every other symbol

### How I am

| Symbol | Identifier | Default meaning |
| --- | --- | --- |
| Low | `glyphonics.state.low` | sad, heavy |
| Confused | `glyphonics.state.confused` | unsure what is asked |
| Masking | `glyphonics.state.masking` | discomfort behind a smile |
| Flat | `glyphonics.state.flat` | neutral affect |
| Softened | `glyphonics.state.softened` | open but fragile |
| Dissociated | `glyphonics.state.dissociated` | fogged, drifting |
| Threshold | `glyphonics.state.threshold` | sensory load rising |

### Core

| Symbol | Identifier | Default meaning |
| --- | --- | --- |
| Recursive core | `glyphonics.core.recursive.core` | deep processor, needs time |
| Subtle signal | `glyphonics.core.subtle.signal` | soft, intuitive presence |
| Open state | `glyphonics.core.open.state` | receptive, present |
| Bloom | `glyphonics.core.bloom` | creative, ready to collaborate |
| Gratitude | `glyphonics.core.gratitude` | gentleness, repair |
| Fragment | `glyphonics.core.fragment` | partial presence, split attention |
| Golden ratio | `glyphonics.core.golden.ratio` | balance, structured thinking |

### Timing

| Symbol | Identifier | Default meaning |
| --- | --- | --- |
| Ellipsis | `glyphonics.temporal.ellipsis` | thinking / processing wall |
| Typing | `glyphonics.temporal.typing` | intent to connect |
| Long pause | `glyphonics.temporal.long.pause` | heavy load, still here |
| Seen | `glyphonics.temporal.seen` | read, no capacity yet |

### Coming back

| Symbol | Identifier | Default meaning |
| --- | --- | --- |
| Re-entry | `glyphonics.reentry.re.entry` | attempting return |
| Transition | `glyphonics.reentry.transition` | shifting state |
| Looping | `glyphonics.reentry.looping` | try again |
| Spiral return | `glyphonics.reentry.spiral.return` | coherent re-entry |
| Slowly | `glyphonics.reentry.slowly` | coming back gently |

### Avatars

| Symbol | Identifier | Default meaning |
| --- | --- | --- |
| Water type | `glyphonics.avatar.water.type` | sensitive: gentle pacing |
| Fire type | `glyphonics.avatar.fire.type` | high energy, wants challenge |
| Ghost type | `glyphonics.avatar.ghost.type` | introspective, needs space |
| Steel type | `glyphonics.avatar.steel.type` | controlled, high masking |
| Cat | `glyphonics.avatar.cat` | autonomy, boundaries |
| Dog | `glyphonics.avatar.dog` | loyalty, connection |
| Reptile | `glyphonics.avatar.reptile` | calm, low arousal |

### Starter set

| Symbol | Identifier | Default meaning |
| --- | --- | --- |
| Spiral | `glyphonics.starter.spiral` | growth, journey |
| Flame | `glyphonics.starter.flame` | passion, strong emotion |
| Nest | `glyphonics.starter.nest` | safety, calm space |
| Echo | `glyphonics.starter.echo` | memory, reflection |
| Track | `glyphonics.starter.track` | curiosity, following a clue |
| Root | `glyphonics.starter.root` | grounding, connection |
| Wing | `glyphonics.starter.wing` | freedom, big thinking |
| Mask | `glyphonics.starter.mask` | roles, hidden truths |
| Starburst | `glyphonics.starter.starburst` | insight: aha! |
| Wave | `glyphonics.starter.wave` | emotion, rhythm, flow |

### Mythemes

| Symbol | Identifier | Default meaning |
| --- | --- | --- |
| Healer | `glyphonics.mytheme.healer` | care, repair |
| Forge | `glyphonics.mytheme.forge` | creative spark |
| Moon | `glyphonics.mytheme.moon` | hidden self |
| Labyrinth | `glyphonics.mytheme.labyrinth` | complexity, deep work |
| Vesica | `glyphonics.mytheme.vesica` | union, threshold |
| Infinity | `glyphonics.mytheme.infinity` | recursion |
| Light | `glyphonics.mytheme.light` | light in darkness |
| Guardian | `glyphonics.mytheme.guardian` | protector |

## Files and licence

- [`symbols.v0.1.json`](https://github.com/TheNovacene/verse-language/blob/main/glyphonics/library/symbols.v0.1.json): the library, for software.
- [`svg/`](https://github.com/TheNovacene/verse-language/tree/main/glyphonics/library/svg): the drawings.

The symbols come from [The Glyphonic Primer v2](https://doi.org/10.5281/zenodo.17696105) and the [Glyphonics keyboard](https://glyphonics.com/keyboard/). The library and its drawings are CC BY-NC-SA 4.0: free to use, share and adapt with credit, never commercially.
