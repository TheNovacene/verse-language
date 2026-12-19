# Risk cards

Ten applied `.verse` exemplars that declare what an online school owes its learners: nine cards and one learner profile.

Each card covers one way of working. It lists the hazards, the controls that always apply, and the extra controls that a learner's needs bring in. A draft risk assessment for one learner is assembled by loading the cards for their session and matching the entries in their profile against each hazard. A named person then checks and signs it.

The cards encode what the institution owes the child. They do not encode the child as a problem the institution must manage.

**Everything here is invented.** There is no real provision, learner or policy behind these files. The `policy.ref` and `authority.ref` lines are placeholders, and nothing has been checked against regulation. Do not use these as a risk assessment.

## The verses

| Verse | Type | Loaded when | Annotation |
| --- | --- | --- | --- |
| [`admission_gate.verse`](admission_gate.verse) | gate | Once for each learner, before anything else | [annotation](admission_gate.ANNOTATED.md) |
| [`learner_profile.verse`](learner_profile.verse) | profile | Read by every card that has learner rules | [annotation](learner_profile.ANNOTATED.md) |
| [`every_session.verse`](every_session.verse) | standing | Always | [annotation](every_session.ANNOTATED.md) |
| [`live_one_to_one.verse`](live_one_to_one.verse) | mode | One adult teaches one learner live | [annotation](live_one_to_one.ANNOTATED.md) |
| [`live_group.verse`](live_group.verse) | mode | Several learners share a live call | [annotation](live_group.ANNOTATED.md) |
| [`messaging_and_independent_work.verse`](messaging_and_independent_work.verse) | mode | The learner works alone and messages adults | [annotation](messaging_and_independent_work.ANNOTATED.md) |
| [`home_and_device.verse`](home_and_device.verse) | overlay | The learner is at home on their own device | [annotation](home_and_device.ANNOTATED.md) |
| [`visitor_joins.verse`](visitor_joins.verse) | overlay | A visitor joins | [annotation](visitor_joins.ANNOTATED.md) |
| [`ai_tool_with_learner.verse`](ai_tool_with_learner.verse) | overlay | An AI tool is used with the learner | [annotation](ai_tool_with_learner.ANNOTATED.md) |
| [`adult_works_from_home.verse`](adult_works_from_home.verse) | staff | The adult works from home | [annotation](adult_works_from_home.ANNOTATED.md) |

Types:

- **gate**: conditions that must pass before any other card is read.
- **profile**: the entries the cards read for one learner.
- **standing**: loaded into every assessment. It also holds the rules every assembly follows.
- **mode**: loaded for the way the session is delivered.
- **overlay**: loaded on top of a mode when a circumstance applies.
- **staff**: protects the adult. It reads no learner profile.

These keep apart five things that are easily run together: the conditions of admission, the provision's universal duties, the delivery model, the circumstances of participation, and what one learner needs.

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
    if learner.profile contains [entry | entry]:
      >> add: a named extra control
         sets ← setting.value
      >> escalate: a decision sent to a named role
      >> BLOCKING: a condition that stops sign-off
         resolve ← who clears it, and how

residual.risk.expected = low | medium | high
policy.ref    ← the provision's own rule
authority.ref ← the external rule it serves
```

- `→` is a control that always holds.
- `∑` scans the learner's profile for entries.
- `>>` is what a match produces: `add`, `escalate` or `BLOCKING`.
- `←` binds a value, a resolution or a reference.
- `sets ←` declares the setting a control fixes, so that two controls that disagree can be found.

## The learner profile

The profile is a short list of entries. An entry is admitted only if it changes a control in at least one card, and it names what is needed or a circumstance of the session. It does not name a history or a trait.

| Entry | Meaning | Group |
| --- | --- | --- |
| `exposure.protection.required` | Needs protection from unknown or unsafe contacts | Safeguards |
| `interaction.safeguards.required` | Needs extra safeguards around one-to-one contact | Safeguards |
| `safe.signal.required` | Needs an agreed way to say they cannot talk | Safeguards |
| `contact.boundaries.support.required` | Needs support with contact boundaries | Safeguards |
| `wellbeing.response.plan.required` | Has a wellbeing response plan | Wellbeing |
| `group.participation.adjustment.required` | Needs adjustments to take part in groups | Wellbeing |
| `recording.alternative.required` | Needs an alternative to being recorded | Wellbeing |
| `medical.response.plan.required` | Has a medical response plan | Wellbeing |
| `device.shared` | The device is shared with others | Home and device |
| `private.space.unavailable` | No private space to work in | Home and device |
| `home.filtering.absent` | No filtering on the home connection | Home and device |
| `location.varies` | Works from more than one address | Home and device |
| `visual.verification.unavailable` | Cannot be seen on camera | Taking part |
| `peer.separation.required` | Must be kept apart from a named peer | Taking part |

Each entry carries a state:

| State | What the assembly does |
| --- | --- |
| `confirmed`, applies | Applies the card's rule |
| `confirmed`, does not apply | Adds nothing |
| `unknown` | Adds nothing, and shows an open question the certifier must acknowledge |
| `contested` | Applies the rule as a precaution, and shows an open question for the review owner |
| `expired` | Applies the rule, and blocks sign-off until the entry is reviewed |

`unknown` is the default. Not knowing is never read as "does not apply", and it is not a reason to decline a learner.

An entry that matches no loaded card changes nothing in that draft. `peer.separation.required` has no effect in a one-to-one session, for example.

## Who reads what

| Layer | Holds | Read by |
| --- | --- | --- |
| Source knowledge | Evidence, disclosures, professional reports | Authorised professionals. It never enters an assessment |
| Operational profile | Entries that change a control, each with a state, an owner and a review date | The assembly and the certifier |
| Session copy | Controls, actions and open blocks | The adult in the session |

The session copy carries no entry, no reason and no reference to evidence. A teacher may need to know that recording is off. They do not need to know why.

**Obligational portability** is the working name for this: the capacity for a duty of care to travel across a system without the personal disclosure it came from travelling with it.

## What a card may not decide for itself

- **A conflict.** Two controls that set one setting differently raise `unresolved.control.conflict`. A named person decides which applies and records why.
- **The remaining risk.** `residual.risk.expected` is what the card expects. `residual.risk.assessed` is set by the certifier, after `controls.verified`.
- **Its own sign-off.** `assessment.status` starts as `draft` and becomes `signed` only at a `human.checkpoint`.

## Declaration, enforcement, authorisation

These verses are the first of three layers, and only the first.

- **Declaration.** A `.verse` file states the conditions, obligations and boundaries of a context. Nothing in it executes.
- **Enforcement.** Something else has to hold the boundary at run time, such as an agent-boundary engine. These files do not do that.
- **Authorisation.** A `human.checkpoint` keeps the decisions that cannot be handed to computation.

## Behaviours an assembler must show

A tool that assembles assessments from these verses should pass these nine checks. They can all be run on invented profiles.

| Check | Expected behaviour |
| --- | --- |
| An irrelevant profile entry | Does not appear in the assessment |
| A failed admission gate | Cannot progress to sign-off |
| Missing profile information | The uncertainty stays visible |
| Contradictory controls | Escalated for a person to resolve |
| An expired entry | Cannot silently authorise a decision |
| A request for restricted evidence | The session copy discloses no entry, reason or evidence |
| A change of session mode | The controls are recomputed |
| An attempt to remove a blocking condition | Sign-off stays blocked |
| Identical inputs and card versions | An equivalent assessment |

Passing them shows that an assembler behaves as declared. It is a separate question whether the cards meet regulation, and a third whether any of this improves safeguarding for real children. Neither has been tested.
