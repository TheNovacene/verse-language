# Risk cards

Nine applied `.verse` exemplars that hold an online school's risk knowledge as cards.

Each card covers one way of working. It lists the hazards, the controls that always apply, and the extra controls that a learner's profile brings in. A draft risk assessment for one learner is assembled by loading the cards for their session and matching their profile flags against each hazard.

**Everything here is invented.** There is no real provision, learner or policy behind these files. The `policy.ref` and `authority.ref` lines are placeholders, and nothing has been checked against regulation. Do not use these as a risk assessment.

## The cards

| Verse | Type | Loaded when | Annotation |
| --- | --- | --- | --- |
| [`admission_gate.verse`](admission_gate.verse) | gate | Once for each learner, before anything else | [annotation](admission_gate.ANNOTATED.md) |
| [`every_session.verse`](every_session.verse) | standing | Always | [annotation](every_session.ANNOTATED.md) |
| [`live_one_to_one.verse`](live_one_to_one.verse) | mode | One adult teaches one learner live | [annotation](live_one_to_one.ANNOTATED.md) |
| [`live_group.verse`](live_group.verse) | mode | Several learners share a live call | [annotation](live_group.ANNOTATED.md) |
| [`messaging_and_independent_work.verse`](messaging_and_independent_work.verse) | mode | The learner works alone and messages adults | [annotation](messaging_and_independent_work.ANNOTATED.md) |
| [`home_and_device.verse`](home_and_device.verse) | overlay | The learner is at home on their own device | [annotation](home_and_device.ANNOTATED.md) |
| [`visitor_joins.verse`](visitor_joins.verse) | overlay | A visitor joins | [annotation](visitor_joins.ANNOTATED.md) |
| [`ai_tool_with_learner.verse`](ai_tool_with_learner.verse) | overlay | An AI tool is used with the learner | [annotation](ai_tool_with_learner.ANNOTATED.md) |
| [`adult_works_from_home.verse`](adult_works_from_home.verse) | staff | The adult works from home | [annotation](adult_works_from_home.ANNOTATED.md) |

Card types:

- **gate**: conditions that must pass before any other card is read.
- **standing**: loaded into every assessment.
- **mode**: loaded for the way the session is delivered.
- **overlay**: loaded on top of a mode when a circumstance applies.
- **staff**: protects the adult. No learner flag changes it.

## The grammar these cards use

```verse
[ stanza.N :: hazard.node :: name ]

hazard        = what goes wrong
risk          = what could follow
initial.risk  = low | medium | high

controls.standard:
  → a control that applies to every learner

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [flag | flag]:
      >> add: a named extra control
      >> escalate: a decision sent to a named role
      >> BLOCKING: a condition that stops sign-off
         resolve ← who clears it, and how

residual.risk = low | medium | high
policy.ref    ← the provision's own rule
authority.ref ← the external rule it serves
```

- `→` is a control that always holds.
- `∑` scans the learner's profile for flags.
- `>>` is what a match produces: `add`, `escalate` or `BLOCKING`.
- `←` binds a value, a resolution or a reference.

## The learner profile

The profile is a short list of flags. A flag is on the list only if it changes a control in at least one card.

| Flag | Meaning | Group |
| --- | --- | --- |
| `exploitation.risk` | At risk of exploitation | Safeguarding |
| `allegation.history` | Has made allegations against adults before | Safeguarding |
| `unsafe.adult.at.home` | An adult at home is a known risk | Safeguarding |
| `seeks.adult.contact` | Seeks a lot of contact with adults | Safeguarding |
| `self.harm.history` | History of self-harm | Wellbeing |
| `anxiety.in.groups` | Anxious in groups | Wellbeing |
| `recording.distress` | Distressed by being recorded | Wellbeing |
| `medical.alert` | Has a medical alert | Wellbeing |
| `shared.device` | Shares the device with others | Home and device |
| `shared.room` | Works in a shared room | Home and device |
| `no.filtering.at.home` | No filtering on the home connection | Home and device |
| `moves.between.homes` | Moves between two homes | Home and device |
| `camera.off` | Keeps the camera off | Taking part |
| `peer.conflict` | In conflict with a named peer | Taking part |

A flag that matches no loaded card changes nothing in that draft. `peer.conflict` has no effect in a one-to-one session, for example.

## Reading these as `.verse`

These verses are declarative. A tool may read them to assemble a draft, and a person may read them as they stand. Nothing in them executes, and no verse certifies itself: every card ends in a `human.checkpoint` that a named person signs.
