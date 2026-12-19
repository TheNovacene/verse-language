# Applied Exemplar Annotation
## Home_And_Device_Risk

This card is an **overlay**. It sits on top of whichever delivery mode is in use and adds the hazards of the learner's own home and device.

The content is invented. It shows how a `.verse` file can hold what a provision owes its learners. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Home_And_Device_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.overlay
:version 0.2-example
:card.type overlay
```

- `:field governance.safety.overlay` places the verse in the safety domain and says what kind of card it is.
- `:version 0.2-example` marks it as an example. A tool reading these files should refuse a version it has not been told to trust.
- `:card.type overlay` tells a reader when the card is loaded.

`~read.with~` names what must be loaded beside this card: Every_Session_Risk, Learner_Profile.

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

## Stanza 1: A device the provision does not control

```verse
[ stanza.1 :: hazard.node :: device.not.controlled ]

hazard        = a device the provision does not control
risk          = other people reach the learner's account, or filtering is absent
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → The learner signs in with the provision's account only
  → The family is told what filtering the provision can and cannot provide

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [device.shared]:
      >> add: Sign out at the end of every session. No saved passwords.
    if learner.profile contains [home.filtering.absent]:
      >> add: The family is given filtering guidance, and the date is recorded.

residual.risk.expected = low
policy.ref    ← acceptable.use.policy §2 [invented]
authority.ref ← online.safety.law [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No profile entry is needed to load them.
- `device.shared` adds a named control. The entry says what is needed. It does not say why.
- `home.filtering.absent` adds a named control. The entry says what is needed. It does not say why.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 2: Other people are in the room

```verse
[ stanza.2 :: hazard.node :: others.in.the.room ]

hazard        = other people are in the room
risk          = the learner cannot speak freely, or is overheard
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → The family knows when sessions happen and that an adult at home should be aware of them

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [private.space.unavailable]:
      >> add: Headphones are used. Sensitive conversations move to a time the learner chooses.
    if learner.profile contains [safe.signal.required]:
      >> escalate: Safeguarding lead agrees how the learner can signal that they cannot talk.
      >> BLOCKING: No agreed signal for "I can't talk now"
         resolve ← Safeguarding lead agrees the signal with the learner and tells the session lead.

residual.risk.expected = low
policy.ref    ← online.safeguarding.policy §3 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The one standard control applies to every learner. No profile entry is needed to load it.
- `private.space.unavailable` adds a named control. The entry says what is needed. It does not say why.
- `safe.signal.required` sends a decision to a named role and raises a blocking condition. The entry says what is needed. It does not say why.
- The block carries its own `resolve` line, so the draft says who clears it and how. Sign-off is refused until it is cleared.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: human checkpoint

```verse
certifier.must.confirm:
  → The family has been told what the provision can and cannot filter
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
