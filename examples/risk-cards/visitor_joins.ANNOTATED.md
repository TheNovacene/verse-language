# Applied Exemplar Annotation
## Visitor_Joins_Risk

This card is an **overlay**. It is loaded for any session that a visitor joins, and it carries a block of its own that no profile entry is needed to raise.

The content is invented. It shows how a `.verse` file can hold what a provision owes its learners. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Visitor_Joins_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.overlay
:version 0.2-example
:card.type overlay
```

- `:field governance.safety.overlay` places the verse in the safety domain and says what kind of card it is.
- `:version 0.2-example` marks it as an example. A tool reading these files should refuse a version it has not been told to trust.
- `:card.type overlay` tells a reader when the card is loaded.

`~read.with~` names what must be loaded beside this card: Every_Session_Risk, Learner_Profile.

## Stanza 0: metadata

```verse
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
```

- The learner is a reference. The verse has no field for a name.
- `assessment.status = draft` is where every assembly starts. Only the human checkpoint can change it.
- A required field left empty stops the draft.
- This card raises a block from its own metadata. The visitor's checks must be confirmed whoever the learner is.

## Stanza 1: An adult the provision has not vetted meets learners

```verse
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
```

- The hazard is named by what goes wrong, and starts at **high** risk.
- The two standard controls apply to every learner. No profile entry is needed to load them.
- `exposure.protection.required` adds a named control. The entry says what is needed. It does not say why.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 2: human checkpoint

```verse
certifier.must.confirm:
  → A member of staff hosts and stays for the whole visit
  → every added control and escalation in this draft has been read
  → controls.verified ← checked as in place, not only listed
  → residual.risk.assessed ← low | medium | high, set by the certifier

assessment.status = signed ← only after every line above
```

- These lines become the sign-off checklist.
- `controls.verified` separates a proposed control from one a person has checked is in place.
- `residual.risk.assessed` is set by the certifier. The card's expected level does not certify itself.
- `assessment.status` becomes `signed` only here. Nothing in the file signs itself.

## What this verse does not do

- It does not execute or enforce. It declares what the provision has decided, and a tool or a person reads it.
- It does not describe the learner. It says what the provision owes them.
- It does not predict behaviour in a live session. The adult's judgement in the moment comes first.
- It does not replace a safeguarding decision. It names who makes one.
