# Applied Exemplar Annotation
## Messaging_And_Independent_Work_Risk

This card is a **delivery mode**. It is loaded when a learner works alone and contacts adults by message.

The content is invented. It shows how a `.verse` file can hold a provision's risk knowledge. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Messaging_And_Independent_Work_Risk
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

## Stanza 1: Harmful content met while working alone

```verse
[ stanza.1 :: hazard.node :: harmful.content.while.alone ]

hazard        = harmful content met while working alone
risk          = distress, with no adult present to notice
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → Set tasks link only to sites an adult has checked
  → The learner knows how to report something that upsets them

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [self.harm.history]:
      >> add: Set materials are checked against the learner's known triggers before they are sent.
    if learner.profile contains [no.filtering.at.home]:
      >> add: Tasks stay inside the platform. No open web searching is set.

residual.risk = low
policy.ref    ← online.safeguarding.policy §6 [invented]
authority.ref ← online.safety.law [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No flag is needed to load them.
- `self.harm.history` (history of self-harm) adds a named control.
- `no.filtering.at.home` (no filtering on the home connection) adds a named control.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 2: A message goes unanswered

```verse
[ stanza.2 :: hazard.node :: message.unanswered ]

hazard        = a message goes unanswered
risk          = a learner who reached out is left without a reply
who.at.risk   = learner
initial.risk  = high

controls.standard:
  → Every learner message gets a reply within the stated time
  → The shared inbox is covered when an adult is away

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [self.harm.history]:
      >> escalate: Any message that raises concern reaches the safeguarding lead the same day.
    if learner.profile contains [seeks.adult.contact]:
      >> add: Reply times are agreed with the learner and written into their plan.

residual.risk = low
policy.ref    ← online.safeguarding.policy §7 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **high** risk.
- The two standard controls apply to every learner. No flag is needed to load them.
- `self.harm.history` (history of self-harm) sends a decision to a named role.
- An escalation with no added control means the card does not know the answer. It names who decides.
- `seeks.adult.contact` (seeks a lot of contact with adults) adds a named control.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: human checkpoint

```verse
certifier.must.confirm:
  → The shared inbox has a named person covering it
  → every added control and escalation in this draft has been read
```

- These lines become the sign-off checklist.
- The verse drafts and a named person decides. Nothing in the file certifies itself.

## What this verse does not do

- It does not execute. It declares what the provision has decided, and a tool or a person reads it.
- It does not predict behaviour in a live session. The adult's judgement in the moment comes first.
- It does not replace a safeguarding decision. It names who makes one.
