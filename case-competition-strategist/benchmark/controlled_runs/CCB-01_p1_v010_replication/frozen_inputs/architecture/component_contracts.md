# Component Contracts — v0.9.1 development

These are logical contracts for the portable skill and future platform. They are implementation-neutral; they do not assume a particular database, model provider or agent framework.

## Shared envelope

Every module request/response should carry:

- `schema_version`: contract version.
- `project_version`: skill/platform release.
- `case_id`: stable case identifier.
- `case_cutoff`: ISO date or explicit `unknown`.
- `input_refs`: stable IDs for case packet, rubric, rules and prior module outputs.
- `provenance`: source IDs and source classes; never just a free-floating claim.
- `uncertainties`: missing, conflicting or low-confidence information.

## Knowledge contract

**Input:** case domain, decision context, geography, time period, competition rules, cutoff, requested depth.

**Output:** ranked knowledge items, each with `knowledge_id`, claim/summary, category, source reference, publisher, publication date, applicable period/geography, reliability label, cutoff status, confidence, limitations and retrieval rationale.

**Acceptance:** no unsupported source metadata; no post-cutoff evidence in a historical decision; retrieval explains relevance; conflicts remain visible.

## Reasoning contract

**Input:** frozen case facts, competition constraints/rubric, Knowledge results, optional tested Intelligence patterns, output schema.

**Output:** decision statement, ranked hypotheses, evidence-to-hypothesis links, root-cause logic, alternatives, criteria/weights, recommendation, quantitative model with formulas and assumptions, implementation logic, risk/stakeholder analysis, KPIs and unresolved questions.

**Acceptance:** separates fact/assumption/inference/recommendation; alternatives are credible; calculations reproducible; recommendation follows evidence and stated criteria; uncertainty is explicit.

## Intelligence contract

**Input:** historical case metadata, winning/participant artifacts where legally and ethically usable, independent judge feedback, benchmark results, known selection/availability biases.

**Output:** pattern record with `pattern_id`, pattern statement, source cases, evidence count, counterexamples, domain/competition scope, confidence, known biases, transfer conditions, expiry/review date and status (`candidate`, `tested`, `rejected`, `retired`).

**Acceptance:** no single winner anecdote becomes a universal rule; patterns preserve provenance; transfer claims are tested on cases not used to derive them; no copying of protected submissions.

## Execution contract

**Input:** approved Reasoning output, requested artifact type, competition format, length/time constraints, templates and brand/style requirements.

**Output:** deliverable files or structured content, source ledger, assumptions register, completion checklist and generation metadata.

**Acceptance:** all required sections present; format and limits met; traceable claims retained; no new factual claims introduced during formatting; outputs are editable where practical.

## Evaluation contract

**Input:** frozen version and input hashes, candidate outputs, rubric, blind mapping held separately, reviewer scores and defect labels.

**Output:** case-level scores, dimension scores, error counts, rater agreement, paired deltas, cohort summaries, confidence/limitations, regression findings and release recommendation.

**Acceptance:** no unblinding before ratings lock; independent contexts documented; P1/P2/P3 reported separately; missing runs never imputed; exploratory results not presented as controlled evidence.

## Change-control contract

A change request must name: owning component, intended behavior change, expected benefit, potential regressions, tests to run, holdout cases, and rollback condition. Changes that cross boundaries require explicit interface updates and versioned migration notes.
