# Applied Exemplar Annotation
## Live_Group_Risk

This card is a **delivery mode**. It is loaded when several learners share a live call.

The content is invented. It shows how a `.verse` file can hold a provision's risk knowledge. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Live_Group_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.modality
:version 0.1-example
:card.type mode
```

- `:field governance.safety.modality` places the verse in the safety domain and says what kind of card it is.
- `:version 0.1-example` marks it as an example. A tool reading these files should refuse a version it has not been told to trust.
- `:card.type mode` tells a reader when the card is loaded.

`~read.with~` names the cards that must be loaded beside this one: Every_Session_Risk and Admission_Gate.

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
    if learner.profile contains [peer.conflict]:
      >> add: Never placed in a breakout room with the named peer. Groups are set before the session.
    if learner.profile contains [exploitation.risk]:
      >> add: Display name shows initials only.

residual.risk = low
policy.ref    ← online.safeguarding.policy §5 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No flag is needed to load them.
- `peer.conflict` (in conflict with a named peer) adds a named control.
- `exploitation.risk` (at risk of exploitation) adds a named control.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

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
    if learner.profile contains [camera.off]:
      >> add: Never asked to turn the camera on in front of the group.
    if learner.profile contains [anxiety.in.groups]:
      >> add: Can take part by chat only. An adult checks in privately in the first five minutes.

residual.risk = low
policy.ref    ← presence.and.belonging.policy §2 [invented]
authority.ref ← equality.law [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No flag is needed to load them.
- `camera.off` (keeps the camera off) adds a named control.
- `anxiety.in.groups` (anxious in groups) adds a named control.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: human checkpoint

```verse
certifier.must.confirm:
  → Chat and breakout settings match this assessment
  → every added control and escalation in this draft has been read
```

- These lines become the sign-off checklist.
- The verse drafts and a named person decides. Nothing in the file certifies itself.

## What this verse does not do

- It does not execute. It declares what the provision has decided, and a tool or a person reads it.
- It does not predict behaviour in a live session. The adult's judgement in the moment comes first.
- It does not replace a safeguarding decision. It names who makes one.
