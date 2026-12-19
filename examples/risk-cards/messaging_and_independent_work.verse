:status applied_exemplar

.verse Messaging_And_Independent_Work_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.modality
:version 0.2-example
:card.type mode

:note Delivery mode. Loaded when a learner works alone and contacts adults by message.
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
    if learner.profile contains [wellbeing.response.plan.required]:
      >> add: Set materials are checked against the response plan before they are sent.
    if learner.profile contains [home.filtering.absent]:
      >> add: Tasks stay inside the platform. No open web searching is set.

residual.risk.expected = low
policy.ref    ← online.safeguarding.policy §6 [invented]
authority.ref ← online.safety.law [unchecked]

---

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
    if learner.profile contains [wellbeing.response.plan.required]:
      >> escalate: Any message that raises concern reaches the safeguarding lead the same day.
    if learner.profile contains [contact.boundaries.support.required]:
      >> add: Reply times are agreed with the learner and written into their plan.

residual.risk.expected = low
policy.ref    ← online.safeguarding.policy §7 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]

---

[ stanza.3 :: human.checkpoint ]

certifier.must.confirm:
  → The shared inbox has a named person covering it
  → every added control and escalation in this draft has been read
  → controls.verified ← checked as in place, not only listed
  → residual.risk.assessed ← low | medium | high, set by the certifier

assessment.status = signed ← only after every line above

---

:end
