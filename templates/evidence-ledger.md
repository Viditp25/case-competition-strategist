# Evidence and assumption ledger

Use one row per material claim, metric, assumption or inference. Keep source date distinct from the date of the underlying event or dataset.

| ID | Claim / metric | Value / unit | Definition / scope | Type | Source and exact locator / formula | Publisher / owner | Publication date | Data period / geography | Reliability / confidence | Limitation / bias | Where used | Verification status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E-01 | | | | CASE FACT / EXTERNAL FACT / ASSUMPTION / ESTIMATE / INFERENCE / RECOMMENDATION | | | | | | | | |

## Verification rules
1. Case facts must point to the exact exhibit or page where possible. External sources must identify a verified section/table/page or other stable locator; never invent one.
2. External facts must link to the inspected source and identify its publication date and data period. Record enough of the definition and scope to distinguish measures that have similar names.
3. Estimates must show the formula, inputs, units, unrounded result and displayed rounding; include a range or scenarios where uncertainty matters.
4. Inferences must state the evidence and reasoning connecting the evidence to the conclusion.
5. Recommendations must link to the diagnosed driver, expected outcome and material trade-off.
6. Do not treat search snippets, testimonials or social posts as definitive evidence.
7. Flag stale, conflicting, unrepresentative or weakly sourced evidence explicitly.
8. Never fabricate a source, interview, customer quote, survey, partnership or result.

## Critical-claim audit
- [ ] Every headline claim has an evidence ID.
- [ ] Every material number has a unit, period, formula and source/assumption.
- [ ] Publication date and data period are not confused.
- [ ] Source definitions, denominators and categories match the claim.
- [ ] Scenario sensitivities are not described as causal attribution without supporting methodology.
- [ ] Important claims are triangulated where feasible.
- [ ] Contradictory evidence and limitations are disclosed.
- [ ] Every headline market size is triangulated across two independent sources (or explicitly flagged single-source), with any gap explained.
- [ ] Zero citations rely on unopened paywalled previews (e.g. Statista/Gartner snippets).
- [ ] Forecasts/projections are explicitly labelled `est.` with forecaster and publication year.
- [ ] Every chart/table carries a consistent `Source: <Publisher> (<domain>), accessed <Mon YYYY>` line on the slide (plus locator when available).
