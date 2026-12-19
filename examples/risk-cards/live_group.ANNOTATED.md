# Applied Exemplar Annotation
## Live_Group_Risk

This card is a **delivery mode**. It is loaded when several learners share a live call.

The content is invented. It shows how a `.verse` file can hold what a provision owes its learners. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Live_Group_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.modality
:version 0.2-example
:card.type mode
```

- `:field governance.safety.modality` places the verse in the safety domain and says what kind of card it is.
- `:version 0.2-example` marks it as an example. A tool reading these files should refuse a version it has not been told to trust.
- `:card.type mode` tells a reader when the card is loaded.

`~read.with~` names what must be loaded beside this card: Every_Session_Risk, Admission_Gate, Learner_Profile.

## Stanza 0: metadata

```verse
[ stanza.0 :: metadata.required ]

learner.ref        ← [reference only | no name]
assessor           ← [role of the person assembling]
date.assessed      ← [date]
date.review        ← [date]
assessment.status  = draft
```

- The learner is a reference. The verse has no field for a name.
- `assessment.status = draft` is where every assembly starts. Only the human checkpoint can change it.
- A required field left empty stops the draft.

## Stanza 1: Learners contact each other privately

```verse
[ stanza.1 :: hazard.node :: private.contact.between.learners ]

hazard        = learners contact each other privately
risk          = bullying or pressure happens where no adult can see it
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → Private chat between learners is off
  → Every breakout room has an adult in it, or breakout rooms are not used

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [peer.separation.required]:
      >> add: Never placed in a breakout room with the named peer. Groups are set before the session.
    if learner.profile contains [exposure.protection.required]:
      >> add: Display name shows initials only.

residual.risk.expected = low
policy.ref    ← online.safeguarding.policy §5 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No profile entry is needed to load them.
- `peer.separation.required` adds a named control. The entry says what is needed. It does not say why.
- `exposure.protection.required` adds a named control. The entry says what is needed. It does not say why.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 2: A learner is put on the spot in front of peers

```verse
[ stanza.2 :: hazard.node :: learner.put.on.the.spot ]

hazard        = a learner is put on the spot in front of peers
risk          = the learner stops coming
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → Cameras are optional
  → Nobody is asked to read aloud without warning

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [visual.verification.unavailable]:
      >> add: Never asked to turn the camera on in front of the group.
    if learner.profile contains [group.participation.adjustment.required]:
      >> add: Can take part by chat only. An adult checks in privately in the first five minutes.

residual.risk.expected = low
policy.ref    ← presence.and.belonging.policy §2 [invented]
authority.ref ← equality.law [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No profile entry is needed to load them.
- `visual.verification.unavailable` adds a named control. The entry says what is needed. It does not say why.
- `group.participation.adjustment.required` adds a named control. The entry says what is needed. It does not say why.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: human checkpoint

```verse
certifier.must.confirm:
  → Chat and breakout settings match this assessment
  → every added control and escalation in this draft has been read
  → controls.verified ← checked as in place, not only listed
  → residual.risk.assessed ← low | medium | high, set by the certifier

assessment.status = signed ← only after every line above
```

- These lines become the sign-off checklist.
- `controls.verified` separates a proposed control from one a person has checked is in place.
- `residual.risk.assessed` is set by the certifier. The card's expected level does not certify itself.
- `assessment.status` becomes `signed` only here. Nothing in the file signs itself.

## What this verse does not do

- It does not execute or enforce. It declares what the provision has decided, and a tool or a person reads it.
- It does not describe the learner. It says what the provision owes them.
- It does not predict behaviour in a live session. The adult's judgement in the moment comes first.
- It does not replace a safeguarding decision. It names who makes one.
