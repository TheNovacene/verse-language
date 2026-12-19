:status applied_exemplar

.verse Home_And_Device_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.overlay
:version 0.2-example
:card.type overlay

:note Overlay. Loaded on top of any delivery mode when the learner works at home
      on a device the provision does not own.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

~read.with~ ← Every_Session_Risk | Learner_Profile

---

[ stanza.0 :: metadata.required ]

learner.ref        ← [reference only | no name]
assessor           ← [role of the person assembling]
date.assessed      ← [date]
date.review        ← [date]
assessment.status  = draft

---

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
    if learner.profile contains [device.shared]:
      >> add: Sign out at the end of every session. No saved passwords.
    if learner.profile contains [home.filtering.absent]:
      >> add: The family is given filtering guidance, and the date is recorded.

residual.risk.expected = low
policy.ref    ← acceptable.use.policy §2 [invented]
authority.ref ← online.safety.law [unchecked]

---

[ stanza.2 :: hazard.node :: others.in.the.room ]

hazard        = other people are in the room
risk          = the learner cannot speak freely, or is overheard
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → The family knows when sessions happen and that an adult at home should be aware of them

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [private.space.unavailable]:
      >> add: Headphones are used. Sensitive conversations move to a time the learner chooses.
    if learner.profile contains [safe.signal.required]:
      >> escalate: Safeguarding lead agrees how the learner can signal that they cannot talk.
      >> BLOCKING: No agreed signal for "I can't talk now"
         resolve ← Safeguarding lead agrees the signal with the learner and tells the session lead.

residual.risk.expected = low
policy.ref    ← online.safeguarding.policy §3 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]

---

[ stanza.3 :: human.checkpoint ]

certifier.must.confirm:
  → The family has been told what the provision can and cannot filter
  → every added control and escalation in this draft has been read
  → controls.verified ← checked as in place, not only listed
  → residual.risk.assessed ← low | medium | high, set by the certifier

assessment.status = signed ← only after every line above

---

:end
