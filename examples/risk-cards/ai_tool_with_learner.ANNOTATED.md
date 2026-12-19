# Applied Exemplar Annotation
## AI_Tool_With_Learner_Risk

This card is an **overlay**. It is loaded when an AI tool is used with the learner.

The content is invented. It shows how a `.verse` file can hold a provision's risk knowledge. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse AI_Tool_With_Learner_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.overlay
:version 0.1-example
:card.type overlay
```

- `:field governance.safety.overlay` places the verse in the safety domain and says what kind of card it is.
- `:version 0.1-example` marks it as an example. A tool reading these files should refuse a version it has not been told to trust.
- `:card.type overlay` tells a reader when the card is loaded.

`~read.with~` names the cards that must be loaded beside this one: Every_Session_Risk.

## Stanza 0: metadata

```verse
[ stanza.0 :: metadata.required ]

learner.ref    ← [reference only | no name]
assessor       ← [role of the person drafting]
date.assessed  ← [date]
date.review    ← [date]
```

- The learner is a reference. The verse has no field for a name.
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
    if learner.profile contains [self.harm.history | seeks.adult.contact]:
      >> add: The tool is used only while an adult is present in the session.
      >> escalate: Safeguarding lead agrees whether this learner uses the tool at all.

residual.risk = low
policy.ref    ← ai.working.agreement §2 [invented]
authority.ref ← statutory.safeguarding.guidance [unchecked]
```

- The hazard is named by what goes wrong, and starts at **high** risk.
- The three standard controls apply to every learner. No flag is needed to load them.
- `self.harm.history` or `seeks.adult.contact` (history of self-harm, seeks a lot of contact with adults) adds a named control and sends a decision to a named role.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 2: human checkpoint

```verse
certifier.must.confirm:
  → The tool is on the provision's approved register
  → every added control and escalation in this draft has been read
```

- These lines become the sign-off checklist.
- The verse drafts and a named person decides. Nothing in the file certifies itself.

## What this verse does not do

- It does not execute. It declares what the provision has decided, and a tool or a person reads it.
- It does not predict behaviour in a live session. The adult's judgement in the moment comes first.
- It does not replace a safeguarding decision. It names who makes one.
