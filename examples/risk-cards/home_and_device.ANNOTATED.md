# Applied Exemplar Annotation
## Home_And_Device_Risk

This card is an **overlay**. It sits on top of whichever delivery mode is in use and adds the hazards of the learner's own home and device.

The content is invented. It shows how a `.verse` file can hold a provision's risk knowledge. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Home_And_Device_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.overlay
:version 0.1-example
:card.type overlay
```

- `:field governance.safety.overlay` places the verse in the safety domain and says what kind of card it is.
- `:version 0.1-example` marks it as an example. A tool reading these files should refuse a version it has not been told to trust.
- `:card.type overlay` tells a reader when the card is loaded.

`~read.with~` names the cards that must be loaded beside this one: Every_Session_Risk.

## Stanza 0: metadata

```verse
[ stanza.0 :: metadata.required ]

learner.ref    ← [reference only | no name]
assessor       ← [role of the person drafting]
date.assessed  ← [date]
date.review    ← [date]
```

- The learner is a reference. The verse has no field for a name.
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
    if learner.profile contains [shared.device]:
      >> add: Sign out at the end of every session. No saved passwords.
    if learner.profile contains [no.filtering.at.home]:
      >> add: The family is given filtering guidance, and the date is recorded.

residual.risk = low
policy.ref    ← acceptable.use.policy §2 [invented]
authority.ref ← online.safety.law [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No flag is needed to load them.
- `shared.device` (shares the device with others) adds a named control.
- `no.filtering.at.home` (no filtering on the home connection) adds a named control.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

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
    if learner.profile contains [shared.room]:
      >> add: Headphones are used. Sensitive conversations move to a time the learner chooses.
    if learner.profile contains [unsafe.adult.at.home]:
      >> escalate: Safeguarding lead agrees how the learner can signal that they cannot talk.
      >> BLOCKING: No agreed signal for "I can't talk now"
         resolve ← Safeguarding lead agrees the signal with the learner and tells the session lead.

residual.risk = low
policy.ref    ← online.safeguarding.policy §3 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The one standard control applies to every learner. No flag is needed to load it.
- `shared.room` (works in a shared room) adds a named control.
- `unsafe.adult.at.home` (an adult at home is a known risk) sends a decision to a named role and raises a blocking condition.
- The block carries its own `resolve` line, so the draft says who clears it and how. Sign-off is refused until it is cleared.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: human checkpoint

```verse
certifier.must.confirm:
  → The family has been told what the provision can and cannot filter
  → every added control and escalation in this draft has been read
```

- These lines become the sign-off checklist.
- The verse drafts and a named person decides. Nothing in the file certifies itself.

## What this verse does not do

- It does not execute. It declares what the provision has decided, and a tool or a person reads it.
- It does not predict behaviour in a live session. The adult's judgement in the moment comes first.
- It does not replace a safeguarding decision. It names who makes one.
