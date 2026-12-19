:status applied_exemplar

.verse Live_Group_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.modality
:version 0.1-example
:card.type mode

:note Delivery mode. Loaded when several learners share a live call.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

~read.with~ ← Every_Session_Risk | Admission_Gate

---

[ stanza.0 :: metadata.required ]

learner.ref    ← [reference only | no name]
assessor       ← [role of the person drafting]
date.assessed  ← [date]
date.review    ← [date]

---

[ stanza.1 :: hazard.node :: private.contact.between.learners ]

hazard        = learners contact each other privately
risk          = bullying or pressure happens where no adult can see it
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → Private chat between learners is off
  → Every breakout room has an adult in it, or breakout rooms are not used

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [peer.conflict]:
      >> add: Never placed in a breakout room with the named peer. Groups are set before the session.
    if learner.profile contains [exploitation.risk]:
      >> add: Display name shows initials only.

residual.risk = low
policy.ref    ← online.safeguarding.policy §5 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]

---

[ stanza.2 :: hazard.node :: learner.put.on.the.spot ]

hazard        = a learner is put on the spot in front of peers
risk          = the learner stops coming
who.at.risk   = learner
initial.risk  = medium

controls.standard:
  → Cameras are optional
  → Nobody is asked to read aloud without warning

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [camera.off]:
      >> add: Never asked to turn the camera on in front of the group.
    if learner.profile contains [anxiety.in.groups]:
      >> add: Can take part by chat only. An adult checks in privately in the first five minutes.

residual.risk = low
policy.ref    ← presence.and.belonging.policy §2 [invented]
authority.ref ← equality.law [unchecked]

---

[ stanza.3 :: human.checkpoint ]

certifier.must.confirm:
  → Chat and breakout settings match this assessment
  → every added control and escalation in this draft has been read

---

:end
