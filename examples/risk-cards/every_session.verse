:status applied_exemplar

.verse Every_Session_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.standing
:version 0.1-example
:card.type standing

:note Standing layer. Loaded into every assessment, whatever the delivery mode.
      It is never issued as a separate document.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

---

[ stanza.0 :: metadata.required ]

learner.ref    ← [reference only | no name]
assessor       ← [role of the person drafting]
date.assessed  ← [date]
date.review    ← [date]

---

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

---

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

---

[ stanza.3 :: human.checkpoint ]

certifier.must.confirm:
  → The learner's location for this session is recorded
  → The second adult on shift is named
  → every added control and escalation in this draft has been read

---

:end
