# Applied Exemplar Annotation
## Live_One_To_One_Risk

This card is a **delivery mode**. It is loaded when one adult teaches one learner in a live call.

The content is invented. It shows how a `.verse` file can hold what a provision owes its learners. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Live_One_To_One_Risk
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

## Stanza 1: Adult and learner alone in a call

```verse
[ stanza.1 :: hazard.node :: adult.and.learner.alone ]

hazard        = adult and learner alone in a call
risk          = harm goes unseen, or a concern cannot be looked into afterwards
who.at.risk   = learner | adult
initial.risk  = high

controls.standard:
  → Sessions happen only on the provision's platform, in scheduled rooms
  → A second adult can enter any room without notice
  → No contact through personal accounts

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [visual.verification.unavailable]:
      >> add: Voice check at the start of each session, and chat check-ins during it.
    if learner.profile contains [interaction.safeguards.required]:
      >> add: Every one-to-one session is recorded.
         sets ← recording.on
      >> escalate: Safeguarding lead agrees the visibility arrangement before the first session.
      >> BLOCKING: One-to-one visibility arrangement not agreed
         resolve ← Safeguarding lead agrees the arrangement and records it.
    if learner.profile contains [exposure.protection.required]:
      >> escalate: Safeguarding lead reviews whether one-to-one is right for this learner.
      >> BLOCKING: Safeguarding review of one-to-one not recorded
         resolve ← Safeguarding lead records the review and its outcome.

residual.risk.expected = low
policy.ref    ← online.safeguarding.policy §4 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **high** risk.
- The three standard controls apply to every learner. No profile entry is needed to load them.
- `visual.verification.unavailable` adds a named control. The entry says what is needed. It does not say why.
- `interaction.safeguards.required` adds a named control, sends a decision to a named role and raises a blocking condition. The entry says what is needed. It does not say why.
- `sets ← recording.on` declares which setting this control fixes. If another loaded control sets `recording` differently, the standing card's `conflict.check` raises a block and a person decides.
- The block carries its own `resolve` line, so the draft says who clears it and how. Sign-off is refused until it is cleared.
- `exposure.protection.required` sends a decision to a named role and raises a blocking condition. The entry says what is needed. It does not say why.
- The block carries its own `resolve` line, so the draft says who clears it and how. Sign-off is refused until it is cleared.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 2: Contact drifts outside sessions

```verse
[ stanza.2 :: hazard.node :: contact.outside.sessions ]

hazard        = contact drifts outside sessions
risk          = a private channel forms that the provision cannot see
who.at.risk   = learner | adult
initial.risk  = medium

controls.standard:
  → Messages go only through the provision's channels, within stated hours

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [contact.boundaries.support.required]:
      >> add: The learner is told which adult replies and when. Out-of-hours messages go to the shared inbox.

residual.risk.expected = low
policy.ref    ← staff.conduct.policy §3 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The one standard control applies to every learner. No profile entry is needed to load it.
- `contact.boundaries.support.required` adds a named control. The entry says what is needed. It does not say why.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: human checkpoint

```verse
certifier.must.confirm:
  → The visibility arrangement for one-to-one sessions is in place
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
