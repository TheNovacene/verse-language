:status applied_exemplar

.verse Visitor_Joins_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.overlay
:version 0.1-example
:card.type overlay

:note Overlay. Loaded for any session that a visitor joins.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

~read.with~ ← Every_Session_Risk

---

[ stanza.0 :: metadata.required ]

learner.ref    ← [reference only | no name]
assessor       ← [role of the person drafting]
date.assessed  ← [date]
date.review    ← [date]
visitor.checks ← [confirmed: yes / no]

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
    if learner.profile contains [exploitation.risk]:
      >> add: The visitor does not see this learner's name. The learner can join view-only.

residual.risk = low
policy.ref    ← visitors.policy §1 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]

---

[ stanza.2 :: human.checkpoint ]

certifier.must.confirm:
  → A member of staff hosts and stays for the whole visit
  → every added control and escalation in this draft has been read

---

:end
