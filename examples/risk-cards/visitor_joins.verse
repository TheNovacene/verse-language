:status applied_exemplar

.verse Visitor_Joins_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.overlay
:version 0.2-example
:card.type overlay

:note Overlay. Loaded for any session that a visitor joins.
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
visitor.checks     ← [confirmed: yes / no]

if visitor.checks != confirmed:
  >> BLOCKING: Visitor's checks not confirmed
     resolve ← Office confirms the checks and records the date.

---

[ stanza.1 :: hazard.node :: unvetted.visitor ]

hazard        = an adult the provision has not vetted meets learners
risk          = a learner is contacted by someone who should not have access
who.at.risk   = learner
initial.risk  = high

controls.standard:
  → The visitor is never alone with learners
  → The visitor joins as a guest, with chat off

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [exposure.protection.required]:
      >> add: The visitor does not see this learner's name. The learner can join view-only.

residual.risk.expected = low
policy.ref    ← visitors.policy §1 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]

---

[ stanza.2 :: human.checkpoint ]

certifier.must.confirm:
  → A member of staff hosts and stays for the whole visit
  → every added control and escalation in this draft has been read
  → controls.verified ← checked as in place, not only listed
  → residual.risk.assessed ← low | medium | high, set by the certifier

assessment.status = signed ← only after every line above

---

:end
