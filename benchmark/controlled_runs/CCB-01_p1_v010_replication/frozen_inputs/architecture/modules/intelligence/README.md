# Intelligence component — operational specification

**Component ID:** INT-01  
**Role:** Learn cautiously from historical cases, winners, judge feedback and evaluation defects. It proposes reusable patterns; it does not store unqualified “winning formulas”.

## Inputs
- Historical case metadata and competition context.
- Winner/participant artifacts that are publicly available or otherwise authorised for use.
- Judge feedback, organiser rubrics and independently rated benchmark results.
- Known selection, publication, survivorship and hindsight biases.

## Evidence hierarchy
1. Independently scored, repeatable benchmark evidence.
2. Multiple independent winner artifacts plus corroborated judge/organiser criteria.
3. Official winner explanations or judge interviews (useful but often self-reported).
4. Single winner stories, blogs, videos and social posts (hypothesis-generating only).

## Pattern lifecycle
`candidate → tested → approved` or `candidate → rejected`; approved patterns may later be `retired` or `under_review`.

A candidate pattern must record:
- Stable pattern ID and concise statement.
- Origin cases and source references.
- Evidence count and evidence type.
- Domains, competition formats and conditions where it may apply.
- Counterexamples and plausible alternative explanations.
- Survivorship, selection, publication and hindsight biases.
- Confidence and validation status.
- Transfer test cases not used to derive the pattern.
- Review/expiry date and owner.

## Workflow
1. Ingest only legally and ethically usable material; never copy protected decks or proprietary submissions.
2. Separate observed artifact features from claims about why a team won.
3. Identify repeated mechanisms, not superficial slide aesthetics or slogans.
4. Search for counterexamples and cases where the same tactic failed.
5. Convert a possible lesson into a falsifiable pattern with scope limits.
6. Test on held-out cases and against actual rubrics.
7. Promote only when evidence is replicated and no material leakage or bias issue remains.
8. Record rejected patterns so they are not rediscovered as facts.

## Quality gates
- A winner is not a causal proof.
- Do not tune on hidden evaluation holdouts.
- Do not infer judge preferences beyond documented evidence.
- Do not universalise patterns across industries or competition formats without transfer tests.
- Never let a pattern override case-specific evidence, rules or user constraints.
- No automatic self-modification of the master skill from a single conversation or score.

## Output
Use `schemas/intelligence-pattern.schema.json`. Return applicable patterns with confidence, evidence links, transfer conditions and warnings. If no tested pattern applies, say so.

## Independent tests
- Provenance test: each pattern links to source cases.
- Counterexample test: known contrary evidence is represented.
- Holdout test: transfer is assessed on cases not used to create the pattern.
- Bias test: selection and survivorship effects are disclosed.
- Overreach test: pattern is not applied outside its validated scope.


**Learning procedure:** See [`learning_loop.md`](learning_loop.md) for post-case capture and change-control safeguards.
