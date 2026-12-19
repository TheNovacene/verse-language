# Applied Exemplar Annotation
## Every_Session_Risk

This card is a **standing layer**. It is loaded into every assessment, so its controls never depend on someone remembering to add them.

The content is invented. It shows how a `.verse` file can hold a provision's risk knowledge. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Every_Session_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.standing
:version 0.1-example
:card.type standing
```

- `:field governance.safety.standing` places the verse in the safety domain and says what kind of card it is.
- `:version 0.1-example` marks it as an example. A tool reading these files should refuse a version it has not been told to trust.
- `:card.type standing` tells a reader when the card is loaded.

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

## Stanza 1: Nobody knows where the learner is

```verse
[ stanza.1 :: hazard.node :: learner.location.unknown ]

hazard        = nobody knows where the learner is
risk          = help cannot be sent in an emergency
who.at.risk   = learner
initial.risk  = high

controls.standard:
  → The learner's location is recorded before the session starts
  → The emergency contact is confirmed every term
  → A second adult on shift is named and reachable

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [moves.between.homes]:
      >> add: Confirm the address at the start of every session, not once a term.
    if learner.profile contains [medical.alert]:
      >> add: The session lead knows the alert and what to do.
      >> BLOCKING: Medical plan not seen by the session lead
         resolve ← Session lead reads the plan and records that they have.

residual.risk = low
policy.ref    ← online.safeguarding.policy §2 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **high** risk.
- The three standard controls apply to every learner. No flag is needed to load them.
- `moves.between.homes` (moves between two homes) adds a named control.
- `medical.alert` (has a medical alert) adds a named control and raises a blocking condition.
- The block carries its own `resolve` line, so the draft says who clears it and how. Sign-off is refused until it is cleared.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 2: A session is recorded, or not recorded, by accident

```verse
[ stanza.2 :: hazard.node :: recording.by.accident ]

hazard        = a session is recorded, or not recorded, by accident
risk          = a record exists that nobody agreed to, or a needed one is missing
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → The recording setting is checked against the recording policy before joining
  → The learner and family know whether sessions are recorded

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [recording.distress]:
      >> add: Recording is off for this learner. A second adult joins in its place.
      >> escalate: Safeguarding lead agrees the alternative arrangement.

residual.risk = low
policy.ref    ← recording.policy §1 [invented]
authority.ref ← data.protection.law [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No flag is needed to load them.
- `recording.distress` (distressed by being recorded) adds a named control and sends a decision to a named role.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: human checkpoint

```verse
certifier.must.confirm:
  → The learner's location for this session is recorded
  → The second adult on shift is named
  → every added control and escalation in this draft has been read
```

- These lines become the sign-off checklist.
- The verse drafts and a named person decides. Nothing in the file certifies itself.

## What this verse does not do

- It does not execute. It declares what the provision has decided, and a tool or a person reads it.
- It does not predict behaviour in a live session. The adult's judgement in the moment comes first.
- It does not replace a safeguarding decision. It names who makes one.
