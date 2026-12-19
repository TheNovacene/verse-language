:status applied_exemplar

.verse AI_Tool_With_Learner_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.overlay
:version 0.2-example
:card.type overlay

:note Overlay. Loaded when an AI tool is used with the learner.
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

[ stanza.1 :: hazard.node :: disclosure.to.a.tool ]

hazard        = a learner tells a tool something an adult needs to know
risk          = a disclosure is made and no person hears it
who.at.risk   = learner
initial.risk  = high

controls.standard:
  → Only tools on the approved register are used
  → Learners are told the tool is not a person, and where to go for help
  → An adult reviews how the tool is used

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [wellbeing.response.plan.required | contact.boundaries.support.required]:
      >> add: The tool is used only while an adult is present in the session.
      >> escalate: Safeguarding lead agrees whether this learner uses the tool at all.

residual.risk.expected = low
policy.ref    ← ai.working.agreement §2 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]

---

[ stanza.2 :: human.checkpoint ]

certifier.must.confirm:
  → The tool is on the provision's approved register
  → every added control and escalation in this draft has been read
  → controls.verified ← checked as in place, not only listed
  → residual.risk.assessed ← low | medium | high, set by the certifier

assessment.status = signed ← only after every line above

---

:end
