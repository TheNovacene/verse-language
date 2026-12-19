# Applied Exemplar Annotation
## Learner_Profile

This verse is the **profile**: the short list of entries the cards read for one learner. It is the only place a learner appears, and it holds as little as it can.

The content is invented. It shows how a `.verse` file can hold what a provision owes its learners. It is not a risk assessment and has not been checked against regulation.

---

## Stanza 1: a profile entry

```verse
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
```

- `applies` and `profile.state` are separate. One says what is the case, the other says how well that is known.
- The default state is `unknown`. A new profile is a list of things nobody has established yet, not a list of things that do not apply.
- `evidence.ref` points to where the evidence is held. The evidence itself is never copied here.
- `review.owner` and `review.due` make every entry time-bound. Past its date an entry becomes `expired`, and the standing card blocks sign-off until it is reviewed.

## Stanza 2: the entry names

```verse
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
```

- Each name says what the provision must do, or states a circumstance of the session.
- No name records a history or a trait. An entry such as `interaction.safeguards.required` says what is owed without saying what happened.
- The names are a middle layer. One entry can change different controls in different cards, so it is not just a control under another name.
- A person authorised to hold the evidence decides that an entry applies. That judgement is made upstream of this file.

## Stanza 3: which entries are admitted

```verse
[ stanza.3 :: entry.admission ]

an entry is admitted to the list only if:
  → it changes a control in at least one card
  → it names a need or a circumstance | not a history | not a trait
  → the evidence behind it is held elsewhere, by those authorised

an entry that changes no control ← removed from the list
```

- This is the test for whether something about a learner belongs in the profile at all: does it change what the provision must do?
- An entry that changes no control is removed. Knowing something is not a reason to record it here.

## Stanza 4: human checkpoint

```verse
[ stanza.4 :: human.checkpoint ]

review.owner.must.confirm:
  → each entry still changes a control
  → each entry is within its review date
  → no entry describes the learner where it could describe what is needed
```

- The list is reviewed by a named role, on a date.

## What this verse does not do

- It does not hold the reasons. Those stay in the source knowledge, with the people authorised to read them.
- It does not travel to the session. The session copy carries controls only.
- It does not make a need permanent. Every entry has a review date and can be withdrawn.
