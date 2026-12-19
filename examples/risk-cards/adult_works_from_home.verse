:status applied_exemplar

.verse Adult_Works_From_Home_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.staff
:version 0.1-example
:card.type staff

:note Staff-facing. Loaded when the adult leading the session works from home.
      It has no learner-profile rules.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

~read.with~ ← Every_Session_Risk

---

[ stanza.0 :: metadata.required ]

learner.ref    ← [reference only | no name]
assessor       ← [role of the person drafting]
date.assessed  ← [date]
date.review    ← [date]

---

[ stanza.1 :: hazard.node :: adult.alone.after.session ]

hazard        = the adult is alone after a difficult session
risk          = a concern is not passed on, or the adult is left unsupported
who.at.risk   = adult | learner
initial.risk  = medium

controls.standard:
  → The adult knows who else is on shift
  → There is a named person to call straight after a difficult session

residual.risk = low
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

residual.risk = low
policy.ref    ← data.protection.policy §5 [invented]
authority.ref ← data.protection.law [unchecked]

---

[ stanza.3 :: human.checkpoint ]

certifier.must.confirm:
  → The adult knows who to call after a difficult session
  → every added control and escalation in this draft has been read

---

:end
