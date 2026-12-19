# Applied Exemplar Annotation
## Adult_Works_From_Home_Risk

This card is **staff-facing**. It protects the adult and the learner's information, and no learner flag changes it.

The content is invented. It shows how a `.verse` file can hold a provision's risk knowledge. It is not a risk assessment and has not been checked against regulation.

---

## Header

```verse
.verse Adult_Works_From_Home_Risk
:author Eve11.Kirstin
:glyph ∑ ⊕ ⇁ Ψ □ ⚯
:protocol CVMP.1.1
:field governance.safety.staff
:version 0.1-example
:card.type staff
```

- `:field governance.safety.staff` places the verse in the safety domain and says what kind of card it is.
- `:version 0.1-example` marks it as an example. A tool reading these files should refuse a version it has not been told to trust.
- `:card.type staff` tells a reader when the card is loaded.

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

## Stanza 1: The adult is alone after a difficult session

```verse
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
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No flag is needed to load them.
- There is no `controls.individualise` block. Nothing about the learner changes this hazard, so nothing about the learner is asked.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 2: The session is seen or heard by the adult's household

```verse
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
```

- The hazard is named by what goes wrong, and starts at **medium** risk.
- The two standard controls apply to every learner. No flag is needed to load them.
- There is no `controls.individualise` block. Nothing about the learner changes this hazard, so nothing about the learner is asked.
- The controls bring the risk to **low**. `policy.ref` and `authority.ref` give each control a line back to the rule it serves. Both are placeholders here.

## Stanza 3: human checkpoint

```verse
certifier.must.confirm:
  → The adult knows who to call after a difficult session
  → every added control and escalation in this draft has been read
```

- These lines become the sign-off checklist.
- The verse drafts and a named person decides. Nothing in the file certifies itself.

## What this verse does not do

- It does not execute. It declares what the provision has decided, and a tool or a person reads it.
- It does not predict behaviour in a live session. The adult's judgement in the moment comes first.
- It does not replace a safeguarding decision. It names who makes one.
