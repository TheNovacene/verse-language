# Applied Exemplar Annotation
## AI_Tool_With_Learner_Risk

This card is an **overlay**. It is loaded when an AI tool is used with the learner.

The content is invented. It shows how a `.verse` file can hold what a provision owes its learners. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse AI_Tool_With_Learner_Risk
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
```

- The learner is a reference. The verse has no field for a name.
- `assessment.status = draft` is where every assembly starts. Only the human checkpoint can change it.
- A required field left empty stops the draft.

## Stanza 1: A learner tells a tool something an adult needs to know

```verse
[ stanza.1 :: hazard.node :: disclosure.to.a.tool ]

hazard        = a learner tells a tool something an adult needs to know
risk          = a disclosure is made and no person hears it
who.at.risk   = learner
initial.risk  = high

controls.standard:
  → Only tools on the approved register are used
  → Learners are told the tool is not a person, and where to go for help
  → An adult reviews how the tool is used

controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [wellbeing.response.plan.required | contact.boundaries.support.required]:
      >> add: The tool is used only while an adult is present in the session.
      >> escalate: Safeguarding lead agrees whether this learner uses the tool at all.

residual.risk.expected = low
policy.ref    ← ai.working.agreement §2 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **high** risk.
- The three standard controls apply to every learner. No profile entry is needed to load them.
- `wellbeing.response.plan.required` or `contact.boundaries.support.required` adds a named control and sends a decision to a named role. The entry says what is needed. It does not say why.
- `residual.risk.expected = low` is what the card expects once the controls are in place. It is not a finding. The assessed level is set by a person at the checkpoint.
- `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 2: human checkpoint

```verse
certifier.must.confirm:
  → The tool is on the provision's approved register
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
