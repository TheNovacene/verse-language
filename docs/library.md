---
title: "Library: risk cards"
layout: default
nav_order: 5
---

# Library: education risk cards

The first domain library is a set of ten verses that declare what an online school owes its learners: nine cards and one learner profile.

**Everything in these verses is invented.** There is no real provision, learner or policy behind them, and nothing has been checked against regulation. Do not use them as a risk assessment.
{: .warning }

Each card covers one way of working. A draft assessment for one learner is assembled by loading the cards for their session and matching the entries in their profile against each hazard. A named person then checks and signs it.

The cards encode what the institution owes the child. They do not encode the child as a problem the institution must manage.

## The verses

| Verse | Type | Loaded when |
| --- | --- | --- |
| [Admission gate](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/admission_gate.verse) | gate | Once for each learner, before anything else |
| [Learner profile](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/learner_profile.verse) | profile | Read by every card that has learner rules |
| [Every session](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/every_session.verse) | standing | Always |
| [Live one-to-one](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/live_one_to_one.verse) | mode | One adult teaches one learner live |
| [Live group](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/live_group.verse) | mode | Several learners share a live call |
| [Messaging and independent work](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/messaging_and_independent_work.verse) | mode | The learner works alone and messages adults |
| [Home and device](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/home_and_device.verse) | overlay | The learner is at home on their own device |
| [Visitor joins](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/visitor_joins.verse) | overlay | A visitor joins |
| [AI tool with learner](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/ai_tool_with_learner.verse) | overlay | An AI tool is used with the learner |
| [Adult works from home](https://github.com/TheNovacene/verse-language/blob/main/examples/risk-cards/adult_works_from_home.verse) | staff | The adult works from home |

Each verse has an annotation beside it in the [same folder](https://github.com/TheNovacene/verse-language/tree/main/examples/risk-cards), which walks through it stanza by stanza.

## What the library shows

- **Five things kept apart.** The conditions of admission, the provision's universal duties, the delivery model, the circumstances of participation, and what one learner needs.
- **A thin profile.** An entry is admitted only if it changes a control in at least one card. It names a need or a circumstance, never a history or a trait.
- **Explicit uncertainty.** An entry that is not known is never read as "does not apply".
- **Conflicts go to a person.** Two controls that disagree raise a block. The verse does not rank them.
- **Obligational portability.** The adult in the session receives the controls, not the reasons behind them.

## Behaviours an assembler must show

A tool that assembles assessments from these verses should pass nine checks, all of which can be run on invented profiles.

| Check | Expected behaviour |
| --- | --- |
| An irrelevant profile entry | Does not appear in the assessment |
| A failed admission gate | Cannot progress to sign-off |
| Missing profile information | The uncertainty stays visible |
| Contradictory controls | Escalated for a person to resolve |
| An expired entry | Cannot silently authorise a decision |
| A request for restricted evidence | The session copy discloses no entry, reason or evidence |
| A change of session mode | The controls are recomputed |
| An attempt to remove a blocking condition | Sign-off stays blocked |
| Identical inputs and card versions | An equivalent assessment |

Passing them shows that an assembler behaves as declared. Whether the cards meet regulation is a separate question, and whether any of this improves safeguarding for real children is a third. Neither has been tested.

## Writing your own library

No contribution process exists yet. For now, the risk cards are the pattern to copy: a profile verse that declares its entries, cards that read it, and a human checkpoint at the end of each.
