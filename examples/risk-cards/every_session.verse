:status applied_exemplar

.verse Every_Session_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.standing
:version 0.2-example
:card.type standing

:note Standing layer. Loaded into every assessment, whatever the delivery mode.
      It also holds the rules every assembly follows: what to do with an entry
      that is not known, with controls that disagree, and with disclosure.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

~read.with~ ← Learner_Profile

---

[ stanza.0 :: metadata.required ]

learner.ref        ← [reference only | no name]
assessor           ← [role of the person assembling]
date.assessed      ← [date]
date.review        ← [date]
assessment.status  = draft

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
    if learner.profile contains [location.varies]:
      >> add: Confirm the address at the start of every session, not once a term.
    if learner.profile contains [medical.response.plan.required]:
      >> add: The session lead knows the plan and what to do.
      >> BLOCKING: Medical response plan not seen by the session lead
         resolve ← Session lead reads the plan and records that they have.

residual.risk.expected = low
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
    if learner.profile contains [recording.alternative.required]:
      >> add: Recording is off for this learner. A second adult joins in its place.
         sets ← recording.off
      >> escalate: Safeguarding lead agrees the alternative arrangement.

residual.risk.expected = low
policy.ref    ← recording.policy §1 [invented]
authority.ref ← data.protection.law [unchecked]

---

[ stanza.3 :: profile.state ]

∑ : scan.learner.profile →
  for each entry that a loaded card reads:
    if profile.state == confirmed and applies == yes:
      >> apply the card's rule
    if profile.state == confirmed and applies == no:
      >> add nothing
    if profile.state == unknown:
      >> add nothing
      >> show: open.question
         acknowledge ← certifier, before sign-off
    if profile.state == contested:
      >> apply the card's rule as a precaution
      >> show: open.question
         resolve ← review.owner
    if profile.state == expired:
      >> apply the card's rule
      >> BLOCKING: profile entry past its review date
         resolve ← review.owner confirms it again or withdraws it

unknown != does.not.apply
unknown != reason.to.decline

---

[ stanza.4 :: conflict.check ]

∑ : scan.active.controls →
  if two controls set one setting differently:
    >> BLOCKING: unresolved.control.conflict
       resolve ← safeguarding lead decides which applies
       rationale.required = true
  if resolved:
    >> keep: the control chosen
    >> set.aside: the other | record who decided, and why

cards.loaded.together ← read as one set by the certifier

---

[ stanza.5 :: disclosure.boundary ]

source.knowledge   ← evidence | disclosures | reports
  held.by ← authorised professionals
  never enters an assessment

operational.profile ← entries that change a control
  read.by ← the assembly and the certifier

session.copy ← controls | actions | open blocks
  read.by ← the adult in the session
  carries no entry | no reason | no evidence.ref

the obligation travels | the disclosure does not

---

[ stanza.6 :: human.checkpoint ]

certifier.must.confirm:
  → The learner's location for this session is recorded
  → The second adult on shift is named
  → The cards loaded for this session have been read together, as one set
  → every added control and escalation in this draft has been read
  → controls.verified ← checked as in place, not only listed
  → residual.risk.assessed ← low | medium | high, set by the certifier

assessment.status = signed ← only after every line above

---

:end
