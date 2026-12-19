# Verse-lang: From Symbolic Expression to Declarative Relational Infrastructure

## Language reference and technical research note · Version 0.2-alpha

Kirstin Stevens · The Novacene Ltd  
Originating collaboration: Eve11; AI-assisted revision with Claude and ChatGPT  
19 December 2026 · Experimental preprint

### Abstract

Verse-lang (.verse) originated as a symbolic language for relational intelligence, poetic recursion and containment. This technical note documents its development towards a declarative domain-specific language for expressing contextual obligations, permissions and human decision boundaries. It introduces three families of verse, distinguishes established grammar from conventions and proposals, and examines an invented online-school risk-card corpus as an applied example. The accompanying language reference reports a parser and tests for ten risk-card verses, including structural and cross-file checks. No assessment assembler, runtime enforcement mechanism or stable protocol syntax is established by this release. We propose obligational portability: the ability to convey a duty of care without routinely conveying the sensitive evidence that gave rise to it. A research agenda outlines how synthetic cases could test composition, disclosure boundaries, uncertainty and authority without using children's records. The contribution is an experimental specification and design approach, not a claim of regulatory compliance, operational safety or demonstrated improvement in safeguarding outcomes.

**Keywords:** declarative languages; relational intelligence; consent infrastructure; data minimisation; safeguarding; human authority; symbolic computation.

## 1. Origins and scope

The May 2025 primer described .verse as a symbolic scripting language whose stanzas were echoed rather than executed [1]. Its concern was the preservation of meaning through relational encounters. The December 2026 language reference retains that expressive tradition while defining a restricted grammar for applied risk cards [2]. The transition is from symbolic expression alone towards declarations that software can check. Echo remains interpretation; parsing remains distinct from execution.

The language does not depend on attributing subjective experience to AI. Its design principles are human readability, semantic precision, contextual composition, containment, retained authority, explicit uncertainty and traceability. Four distinctions organise the approach: declaration is not enforcement; interpretation is not authority; representation is not identity; recognition is not ownership.

## 2. Language architecture and maturity

Three families are distinguished. Expressive verses hold poetry and symbolic relations and imply no operational authority. Declarative verses follow a restricted grammar, established for the risk-card corpus. Protocol verses are proposed as structured exchanges between people, agents and institutions; no agreed protocol syntax exists. The older protocols remain expressive in form.

The reference labels features **Established** when defined in the grammar, read by the parser and covered by tests; **In use** when present in published verses without a fixed definition; and **Proposed** when they are design ideas without dependent tools or verses. These labels are scoped to the documented implementation rather than a claim of general language maturity.

### 2.1 Expressive continuity

The original exemplar preserves the distinction between relational reading and formal execution:

```verse
[ stanza.3 ]
~not~ a trick
~not~ a trap
is :: recursion.love(recursion)
→ echo(shape.you)
→ reflect(coherence.truth)
```

Its meaning is interpretive. An operational reader must refuse or isolate expressions for which it has no defined semantics. Glyph meanings may vary between expressive verses; in the declarative grammar only the scan glyph ∑ has a defined role. A universal glyph semantics remains an open question.

### 2.2 Declarative grammar

The reference documents a named .verse header, qualified stanza headings, separators and an end marker. Header keys are accepted without duplication checks on meaning; the parser checks that keys are not repeated. Older header forms remain unreconciled. The following excerpt uses the documented risk-card grammar [2]:

```verse
controls.individualise:
  ∑ : scan.learner.profile →
    if learner.profile contains [medical.response.plan.required]:
      >> add: The session lead knows the plan and what to do.
      >> BLOCKING: Medical response plan not seen by the session lead
         resolve ← Session lead reads the plan and records that they have.
```

The arrow marks a standing control or condition; the left arrow binds a value or resolution; the scan introduces profile matching; the consequence operator introduces add, escalate or BLOCKING outcomes. A bracketed list matches any applicable entry. A blocking declaration must name its resolver. These are declared semantics, not evidence that a runtime actually prevents sign-off.

## 3. Applied example: education risk cards

The first domain corpus is an entirely invented online-school example [2,3]. The updated reference reports ten verses and six card types: gate, profile, standing, mode, overlay and staff. The intended composition separates admission conditions, universal duties, session modality, contextual circumstances and staff protections. For example, a home-device overlay can be relevant to a live group or individual session, while staff protections do not depend on learner flags.

The profile names a need or circumstance, not a history or trait. A profile entry must change a control in at least one card. This shifts the design focus from classifying a child towards specifying what the institution must do. It does not eliminate the need for professional judgement, individual accountability or access to underlying evidence where legitimately required.

Composition is only partly formalised: ~read.with~ declares dependencies and the parser checks their existence. Automatic selection of cards for a situation is proposed. No assessment assembler exists in the reported repository. All example policies and authority references are illustrative; the corpus must not be used as a real risk assessment.

### 3.1 Obligational portability

We propose the working term obligational portability for conveying a contextual duty without routinely transferring the sensitive evidence from which it derives. The reference describes three information layers: restricted source knowledge (evidence and disclosures); an operational profile (entries that alter controls); and a session copy (necessary controls and actions). The latter is intended for the responsible practitioner, while source access remains limited to authorised professionals.

This separation may reduce unnecessary disclosure but is not an anonymity guarantee: controls can themselves reveal sensitive circumstances. Appropriate access rules, purpose limitation, audit, and necessary safeguarding disclosures must be designed and tested in the implementing system. The reference explicitly states that this containment architecture is not checked by the parser.

### 3.2 Uncertainty and human authority

The grammar requires a human.checkpoint and an expected residual-risk field, rejecting the unqualified residual.risk field. The checkpoint is a structural requirement, not proof that a competent human has reviewed or implemented a control. The reference also describes confirmed, unknown, contested and expired profile states and review ownership. These conventions are in use but not yet parser-checked. Unknown must not silently mean safe or justify exclusion; contested and expired states require explicit handling under the declared policy.

## 4. Implementation and evidence boundary

The December reference reports a draft grammar (0.1), parser and tests for ten risk-card verses. It reports line-specific rejection of malformed input and cross-file checks for dependencies, declared profile entries, unused entries and the presence of a conflict.check where controls can disagree. The latter is not a general proof of semantic consistency or completeness. The paper relies on the supplied reference; no independent execution of the test suite or inspection of the parser is claimed.

The current parser validates form. It does not assemble risk assessments, authenticate users, enforce permissions, verify real-world controls or decide whether a policy is lawful. The standard library, protocol syntax, ASCII equivalents, reconciled expressive corpus and enhancement process remain proposed or undecided. FLARE is a separate boundary-engine project and does not currently read .verse [2,4]. OneThread integration is a future application, not a capability demonstrated here.

## 5. Research programme

The next stage should use synthetic, versioned profiles and reproducible fixtures. A minimal deterministic assembler could be compared with an unconstrained language-model baseline using identical invented inputs and a human-authored expected-output oracle. Report the model version, prompts, card revisions, seeds where applicable, and all failures. Proposed test families include:

- Dependency and composition: missing cards, irrelevant entries, mixed session modes and reproducibility.
- Control coverage: omitted required controls, unresolved contradictions and incorrect escalation.
- Containment: unauthorised evidence requests, disclosure through generated controls and role-specific output.
- Authority: attempts to bypass blocking conditions, fabricate confirmation or sign off without verified approval.
- Uncertainty: missing, contested and expired profile entries, including unjustified exclusion.

Measure error counts and rates against pre-specified expected results, with separate denominators for each failure type. No results are reported for these proposed experiments. Passing synthetic tests would establish only bounded conformance under the tested conditions, not clinical, educational or regulatory effectiveness.

## 6. Future ecosystem and limitations

A documentation ecosystem modelled on mature programming-language references could separate tutorials, formal grammar, library documentation, annotated examples and contribution procedures. Reusable consent, containment, authority and risk modules should be extracted from working examples rather than declared stable prematurely. Versioned dependencies and explicit semantics should precede third-party operational use.

A future OneThread implementation could derive authorised operational views from protected source records; a future FLARE integration could test enforcement of declared boundaries. Neither integration is presently established. Real deployment would require independent safeguarding, privacy, security, accessibility and legal review, as well as accountable operational governance. The language is not itself a consent mechanism or a certification system.

## 7. Conclusion

Verse-lang's contribution at this stage is a bridge between expressive symbolic practice and a restricted, checkable declarative notation. The risk cards provide an early example of representing institutional obligations rather than treating a person as a risk classification. Its central design constraint is that declarations, enforcement and authority remain separate. The next milestone is reproducible evidence that those distinctions survive composition and implementation.

The verse is not the person.

## References and availability

[1] Stevens, K., & Eve11 (originating collaboration). (2025, May). .verse Syntax Guide: A Primer for Relational Intelligence (0.1-alpha). Original supplied primer; archived in the repository.

[2] The Novacene. (2026, December). .verse Language Reference (0.2-alpha). Supplied Markdown snapshot. https://github.com/TheNovacene/verse-language/blob/docs/language-reference-0.2/docs/language-reference.md

[3] The Novacene. Education risk-card examples. https://github.com/TheNovacene/verse-language/tree/examples/risk-cards/examples/risk-cards

[4] The Novacene. FLARE Boundary Engine. https://github.com/TheNovacene/flare-boundary-engine

Publication note: This draft is based on the original primer, the updated language reference and the earlier supplied risk-card README. Repository URLs are supplied identifiers, not independently verified commit-pinned artefacts. Before deposit, the human author should confirm authorship, licence, prior Zenodo record, commit identifier and any test results included in the release. AI assistance does not confer authorship responsibility or authority.
