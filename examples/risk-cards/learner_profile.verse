:status applied_exemplar

.verse Learner_Profile
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.profile
:version 0.2-example
:card.type profile

:note Profile. The short list of entries that the cards read for one learner.
      It holds what the provision must do or a circumstance of the session.
      It holds no history, no diagnosis and no evidence.
      Invented example. No real provision, learner or policy is described.
      Not checked against regulation.

---

[ stanza.0 :: metadata.required ]

learner.ref   ← [reference only | no name]
profile.owner ← [named role]

---

[ stanza.1 :: profile.entry ]

entry         = [one name from stanza.2]
applies       = yes | no
profile.state = confirmed | unknown | contested | expired

evidence.ref  ← restricted.source [a pointer | never the evidence]
review.owner  ← named.role
review.due    ← date

default: profile.state = unknown
if date > review.due:
  >> profile.state = expired

---

[ stanza.2 :: entry.names ]

safeguards:
  → exposure.protection.required
      needs protection from unknown or unsafe contacts
  → interaction.safeguards.required
      needs extra safeguards around one-to-one contact
  → safe.signal.required
      needs an agreed way to say they cannot talk
  → contact.boundaries.support.required
      needs support with contact boundaries

wellbeing:
  → wellbeing.response.plan.required
      has a wellbeing response plan
  → group.participation.adjustment.required
      needs adjustments to take part in groups
  → recording.alternative.required
      needs an alternative to being recorded
  → medical.response.plan.required
      has a medical response plan

home.and.device:
  → device.shared
      the device is shared with others
  → private.space.unavailable
      no private space to work in
  → home.filtering.absent
      no filtering on the home connection
  → location.varies
      works from more than one address

taking.part:
  → visual.verification.unavailable
      cannot be seen on camera
  → peer.separation.required
      must be kept apart from a named peer

---

[ stanza.3 :: entry.admission ]

an entry is admitted to the list only if:
  → it changes a control in at least one card
  → it names a need or a circumstance | not a history | not a trait
  → the evidence behind it is held elsewhere, by those authorised

an entry that changes no control ← removed from the list

---

[ stanza.4 :: human.checkpoint ]

review.owner.must.confirm:
  → each entry still changes a control
  → each entry is within its review date
  → no entry describes the learner where it could describe what is needed

---

:end
