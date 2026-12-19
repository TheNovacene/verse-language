# Applied Exemplar Annotation
## Admission_Gate

This card is a **gate**. It runs once for each learner, before any session is assessed, and it has no hazards.

The content is invented. It shows how a `.verse` file can hold what a provision owes its learners. It is not a risk assessment and has not been checked against regulation.

---

## Header

- `:card.type gate` tells a reader that this verse is checked first and only once per learner.
- `:version 0.2-example` marks it as an example.

## Stanza 1: the gate

```verse
[ stanza.1 :: gate.check :: before.first.session ]

gate: each must be confirmed before any session is assessed:
  → referral.information.verified
      resolve ← Office confirms the referral details with the referrer.
  → online.agreed.as.suitable.for.this.learner
      resolve ← Provision lead records the suitability decision.
  → a.responsible.adult.is.named
      resolve ← Family or commissioner names the adult and a phone number.

if.any.gate.fails:
  >> BLOCKING: no session card is loaded for this learner
```

- A gate lists conditions, where a hazard node lists controls. Each condition is either confirmed or not.
- Each condition carries a `resolve` line that names who confirms it.
- `if.any.gate.fails` raises one block for the whole learner. No session card is read until it clears.
- The second gate is where a provision's decision to decline a referral is recorded. That decision is made here, openly, and not by an unknown entry later on.

## Stanza 2: human checkpoint

```verse
[ stanza.2 :: human.checkpoint ]

certifier.must.confirm:
  → each gate was confirmed by the role named in its resolve line
  → the date of each confirmation is recorded
```

- The gate is passed by people. The verse records that they did it and when.

## What this verse does not do

- It does not decide whether a learner is suitable. It refuses to go on until someone has decided.
- It does not execute or enforce. It declares what the provision has decided, and a tool or a person reads it.
