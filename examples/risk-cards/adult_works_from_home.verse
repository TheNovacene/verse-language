:status applied_exemplar

.verse Adult_Works_From_Home_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.staff
:version 0.2-example
:card.type staff

:note Staff-facing. Loaded when the adult leading the session works from home.
      It reads no learner profile.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

~read.with~ ← Every_Session_Risk

---

[ stanza.0 :: metadata.required ]

learner.ref        ← [reference only | no name]
assessor           ← [role of the person assembling]
date.assessed      ← [date]
date.review        ← [date]
assessment.status  = draft

---

[ stanza.1 :: hazard.node :: adult.alone.after.session ]

hazard        = the adult is alone after a difficult session
risk          = a concern is not passed on, or the adult is left unsupported
who.at.risk   = adult | learner
initial.risk  = medium

controls.standard:
  → The adult knows who else is on shift
  → There is a named person to call straight after a difficult session

residual.risk.expected = low
policy.ref    ← lone.working.policy §1 [invented]
authority.ref ← health.and.safety.law [unchecked]

---

[ stanza.2 :: hazard.node :: session.overheard.at.home ]

hazard        = the session is seen or heard by the adult's household
risk          = a learner's information reaches someone with no right to it
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → The screen cannot be seen by others in the home
  → Headphones are used

residual.risk.expected = low
policy.ref    ← data.protection.policy §5 [invented]
authority.ref ← data.protection.law [unchecked]

---

[ stanza.3 :: human.checkpoint ]

certifier.must.confirm:
  → The adult knows who to call after a difficult session
  → every added control and escalation in this draft has been read
  → controls.verified ← checked as in place, not only listed
  → residual.risk.assessed ← low | medium | high, set by the certifier

assessment.status = signed ← only after every line above

---

:end
