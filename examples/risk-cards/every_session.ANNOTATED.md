# Applied Exemplar Annotation
## Every_Session_Risk

This card is a **standing layer**. It is loaded into every assessment, so its controls never depend on someone remembering to add them. It also holds the three rules every assembly follows.

The content is invented. It shows how a `.verse` file can hold what a provision owes its learners. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Every_Session_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.standing
:version 0.2-example
:card.type standing
```

- `:field governance.safety.standing` places the verse in the safety domain and says what kind of card it is.
- `:version 0.2-example` marks it as an example. A tool reading these files should refuse a version it has not been told to trust.
- `:card.type standing` tells a reader when the card is loaded.

`~read.with~` names what must be loaded beside this card: Learner_Profile.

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
    if learner.profile contains [location.varies]:
      >> add: Confirm the address at the start of every session, not once a term.
    if learner.profile contains [medical.response.plan.required]:
      >> add: The session lead knows the plan and what to do.
      >> BLOCKING: Medical response plan not seen by the session lead
         resolve ← Session lead reads the plan and records that they have.

residual.risk.expected = low
policy.ref    ← online.safeguarding.policy §2 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **high** risk.
- The three standard controls apply to every learner. No profile entry is needed to load them.
- `location.varies` adds a named control. The entry says what is needed. It does not say why.
- `medical.response.plan.required` adds a named control and raises a blocking condition. The entry says what is needed. It does not say why.
- The block carries its own `resolve` line, so the draft says who clears it and how. Sign-off is refused until it is cleared.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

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
    if learner.profile contains [recording.alternative.required]:
      >> add: Recording is off for this learner. A second adult joins in its place.
         sets ← recording.off
      >> escalate: Safeguarding lead agrees the alternative arrangement.

residual.risk.expected = low
policy.ref    ← recording.policy §1 [invented]
authority.ref ← data.protection.law [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No profile entry is needed to load them.
- `recording.alternative.required` adds a named control and sends a decision to a named role. The entry says what is needed. It does not say why.
- `sets ← recording.off` declares which setting this control fixes. If another loaded control sets `recording` differently, the standing card's `conflict.check` raises a block and a person decides.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: the state of a profile entry

```verse
[ stanza.3 :: profile.state ]

∑ : scan.learner.profile →
  for each entry that a loaded card reads:
    if profile.state == confirmed and applies == yes:
      >> apply the card's rule
    if profile.state == confirmed and applies == no:
      >> add nothing
    if profile.state == unknown:
      >> add nothing
      >> show: open.question
         acknowledge ← certifier, before sign-off
    if profile.state == contested:
      >> apply the card's rule as a precaution
      >> show: open.question
         resolve ← review.owner
    if profile.state == expired:
      >> apply the card's rule
      >> BLOCKING: profile entry past its review date
         resolve ← review.owner confirms it again or withdraws it

unknown != does.not.apply
unknown != reason.to.decline
```

- Every profile entry carries a state. This stanza says what each state does.
- `unknown` adds nothing and stays visible. The certifier has to acknowledge it before signing. Not knowing is never read as "does not apply".
- `unknown != reason.to.decline` stops uncertainty becoming a quiet ground for turning a learner away.
- `contested` applies the rule as a precaution and sends the question to the review owner.
- `expired` keeps the rule applied and blocks sign-off. An entry past its review date cannot authorise a decision.

## Stanza 4: controls that disagree

```verse
[ stanza.4 :: conflict.check ]

∑ : scan.active.controls →
  if two controls set one setting differently:
    >> BLOCKING: unresolved.control.conflict
       resolve ← safeguarding lead decides which applies
       rationale.required = true
  if resolved:
    >> keep: the control chosen
    >> set.aside: the other | record who decided, and why

cards.loaded.together ← read as one set by the certifier
```

- Two cards can each be sound and still disagree once loaded together.
- A control may declare the setting it fixes with `sets ←`. Two controls that set one setting differently are a conflict.
- The verse does not rank them. It blocks, names who decides, and requires a reason.
- `cards.loaded.together` makes the combination itself something the certifier reads, not only each card.

## Stanza 5: the disclosure boundary

```verse
[ stanza.5 :: disclosure.boundary ]

source.knowledge   ← evidence | disclosures | reports
  held.by ← authorised professionals
  never enters an assessment

operational.profile ← entries that change a control
  read.by ← the assembly and the certifier

session.copy ← controls | actions | open blocks
  read.by ← the adult in the session
  carries no entry | no reason | no evidence.ref

the obligation travels | the disclosure does not
```

- Three layers hold three kinds of knowledge, and each has its own readers.
- Source knowledge never enters an assessment. The profile holds only entries that change a control.
- The session copy carries controls and actions. It carries no entry, no reason and no reference to evidence.
- This is how a duty of care travels to the adult in the session without the disclosure behind it travelling too.

## Stanza 6: human checkpoint

```verse
certifier.must.confirm:
  → The learner's location for this session is recorded
  → The second adult on shift is named
  → The cards loaded for this session have been read together, as one set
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
