:status applied_exemplar

.verse Live_One_To_One_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.modality
:version 0.1-example
:card.type mode

:note Delivery mode. Loaded when one adult teaches one learner in a live call.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

~read.with~ ← Every_Session_Risk | Admission_Gate

---

[ stanza.0 :: metadata.required ]

learner.ref    ← [reference only | no name]
assessor       ← [role of the person drafting]
date.assessed  ← [date]
date.review    ← [date]

---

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
    if learner.profile contains [seeks.adult.contact]:
      >> add: The learner is told which adult replies and when. Out-of-hours messages go to the shared inbox.

residual.risk = low
policy.ref    ← staff.conduct.policy §3 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]

---

[ stanza.3 :: human.checkpoint ]

certifier.must.confirm:
  → The visibility arrangement for one-to-one sessions is in place
  → every added control and escalation in this draft has been read

---

:end
