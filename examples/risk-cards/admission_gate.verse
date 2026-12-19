:status applied_exemplar

.verse Admission_Gate
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.gate
:version 0.2-example
:card.type gate

:note Gate. Runs once for each learner, before any session card is loaded.
      It has no hazards. It holds the checks that must pass first.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

---

[ stanza.0 :: metadata.required ]

learner.ref        ← [reference only | no name]
assessor           ← [role of the person assembling]
date.assessed      ← [date]
date.review        ← [date]
assessment.status  = draft

---

[ stanza.1 :: gate.check :: before.first.session ]

gate: each must be confirmed before any session is assessed:
  → referral.information.verified
      resolve ← Office confirms the referral details with the referrer.
  → online.agreed.as.suitable.for.this.learner
      resolve ← Provision lead records the suitability decision.
  → a.responsible.adult.is.named
      resolve ← Family or commissioner names the adult and a phone number.

if.any.gate.fails:
  >> BLOCKING: no session card is loaded for this learner

---

[ stanza.2 :: human.checkpoint ]

certifier.must.confirm:
  → each gate was confirmed by the role named in its resolve line
  → the date of each confirmation is recorded

---

:end
