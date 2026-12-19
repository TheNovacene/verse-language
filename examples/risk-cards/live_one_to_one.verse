:status applied_exemplar

.verse Live_One_To_One_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.modality
:version 0.2-example
:card.type mode

:note Delivery mode. Loaded when one adult teaches one learner in a live call.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

~read.with~ ← Every_Session_Risk | Admission_Gate | Learner_Profile

---

[ stanza.0 :: metadata.required ]

learner.ref        ← [reference only | no name]
assessor           ← [role of the person assembling]
date.assessed      ← [date]
date.review        ← [date]
assessment.status  = draft

---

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

---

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

---

[ stanza.3 :: human.checkpoint ]

certifier.must.confirm:
  → The visibility arrangement for one-to-one sessions is in place
  → every added control and escalation in this draft has been read
  → controls.verified ← checked as in place, not only listed
  → residual.risk.assessed ← low | medium | high, set by the certifier

assessment.status = signed ← only after every line above

---

:end
