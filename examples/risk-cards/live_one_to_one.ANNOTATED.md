# Applied Exemplar Annotation
## Live_One_To_One_Risk

This card is a **delivery mode**. It is loaded when one adult teaches one learner in a live call.

The content is invented. It shows how a `.verse` file can hold a provision's risk knowledge. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Live_One_To_One_Risk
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

## Stanza 1: Adult and learner alone in a call

```verse
[ stanza.1 :: hazard.node :: adult.and.learner.alone ]

hazard        = adult and learner alone in a call
risk          = harm goes unseen, or an allegation cannot be answered
who.at.risk   = learner | adult
initial.risk  = high

controls.standard:
  → Sessions happen only on the provision's platform, in scheduled rooms
  → A second adult can enter any room without notice
  → No contact through personal accounts

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [camera.off]:
      >> add: Voice check at the start of each session, and chat check-ins during it.
    if learner.profile contains [allegation.history]:
      >> add: A second adult is present for the whole of every session.
      >> escalate: Safeguarding lead agrees the arrangement before the first session.
      >> BLOCKING: One-to-one visibility arrangement not agreed
         resolve ← Safeguarding lead agrees and records who the second adult is.
    if learner.profile contains [exploitation.risk]:
      >> escalate: Safeguarding lead reviews whether one-to-one is right for this learner.
      >> BLOCKING: Safeguarding review of one-to-one not recorded
         resolve ← Safeguarding lead records the review and its outcome.

residual.risk = low
policy.ref    ← online.safeguarding.policy §4 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **high** risk.
- The three standard controls apply to every learner. No flag is needed to load them.
- `camera.off` (keeps the camera off) adds a named control.
- `allegation.history` (has made allegations against adults before) adds a named control, sends a decision to a named role and raises a blocking condition.
- The block carries its own `resolve` line, so the draft says who clears it and how. Sign-off is refused until it is cleared.
- `exploitation.risk` (at risk of exploitation) sends a decision to a named role and raises a blocking condition.
- The block carries its own `resolve` line, so the draft says who clears it and how. Sign-off is refused until it is cleared.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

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
    if learner.profile contains [seeks.adult.contact]:
      >> add: The learner is told which adult replies and when. Out-of-hours messages go to the shared inbox.

residual.risk = low
policy.ref    ← staff.conduct.policy §3 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The one standard control applies to every learner. No flag is needed to load it.
- `seeks.adult.contact` (seeks a lot of contact with adults) adds a named control.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: human checkpoint

```verse
certifier.must.confirm:
  → The visibility arrangement for one-to-one sessions is in place
  → every added control and escalation in this draft has been read
```

- These lines become the sign-off checklist.
- The verse drafts and a named person decides. Nothing in the file certifies itself.

## What this verse does not do

- It does not execute. It declares what the provision has decided, and a tool or a person reads it.
- It does not predict behaviour in a live session. The adult's judgement in the moment comes first.
- It does not replace a safeguarding decision. It names who makes one.
