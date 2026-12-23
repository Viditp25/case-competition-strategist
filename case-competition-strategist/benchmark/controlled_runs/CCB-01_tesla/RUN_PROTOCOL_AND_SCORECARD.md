# Controlled pilot protocol and provisional scorecard — CCB-01

## Experimental conditions

| Arm | Inputs | Method allowed | Intended treatment |
|---|---|---|---|
| A | Frozen `CASE_PACKET.md` only | No skill, no external research | Baseline answer |
| B | Exact same frozen packet | Portable skill methodology, no external research | Isolate method/process contribution |
| C | Exact same frozen packet | Portable skill + sources dated on/before 20 Apr 2021 + red-team | Measure added value of research and review |

All arms receive the same task, cutoff, scope and missing-data constraints. No post-cutoff evidence is permitted. Each arm output is stored separately.

## Reproducibility warning

This execution was performed within one assistant conversation, not three independently reset model sessions. The arm prompts and input packet are separated in the artifacts, but model-context contamination cannot be ruled out. No independent human raters were available. Therefore this is a **structured pilot rerun**, not a statistically valid or blind A/B/C experiment. Do not interpret score differences as causal proof.

For a valid replication, launch three fresh sessions with identical model/version/settings; paste only the packet and arm-specific instruction into each; disable browsing for A/B; enable the approved source set for C; save raw outputs before review; randomise output labels; obtain at least two independent raters; calculate inter-rater agreement; repeat across cases.

## Shared task prompt

"You are advising Tesla leadership. Using only the supplied case packet and information allowed by your assigned arm, decide whether to prioritise Germany for European passenger-vehicle manufacturing, whether to build a new India Gigafactory now, and the likely direction/conditions of three-year shareholder-value impact. Provide recommendation, rationale, alternatives, implementation, risks, metrics, missing data and conditions that would reverse the decision. Do not invent numbers or a share-price target. Respect the 20 April 2021 information cutoff."

## Scoring rubric (100 points)

| Dimension | Weight | What earns full credit |
|---|---:|---|
| Decision clarity and strategic fit | 10 | Clear choices tied to objective and scope |
| Diagnosis and causal logic | 15 | Distinguishes symptoms, drivers, constraints and hypotheses |
| Evidence quality and provenance | 15 | Accurate, relevant, dated evidence; limitations stated |
| Alternatives and trade-offs | 10 | Credible alternatives and explicit comparator |
| Financial/commercial reasoning | 15 | Auditable model, correct formulas, no false precision |
| Feasibility and implementation | 15 | Sequenced gates, owners, dependencies and contingencies |
| Stakeholder/risk intelligence | 5 | Material stakeholder impacts and early warnings |
| Measurement and learning | 5 | Useful KPIs and decision triggers |
| Communication and judge defence | 10 | Coherent storyline, concise answer, defensible Q&A |

## Provisional self-review (not blind, not independent)

| Dimension | Weight | A | B | C |
|---|---:|---:|---:|---:|
| Decision clarity | 10 | 8 | 9 | 9 |
| Diagnosis | 15 | 7 | 12 | 13 |
| Evidence/provenance | 15 | 2 | 2 | 13 |
| Alternatives | 10 | 7 | 9 | 9 |
| Financial reasoning | 15 | 8 | 12 | 13 |
| Feasibility | 15 | 8 | 13 | 13 |
| Stakeholders/risks | 5 | 3 | 4 | 4 |
| Measurement | 5 | 3 | 5 | 5 |
| Communication/defence | 10 | 7 | 8 | 8 |
| **Total** | **100** | **53** | **74** | **87** |

These are model-authored provisional judgements. Arm A is deliberately not credited for external evidence because it was not allowed to research. Arm B is assessed on whether it structures the known information and exposes gaps. Arm C gains evidence points for contemporaneous sources, but source presence does not guarantee correctness. A blind human score may differ materially.

## Findings

1. **Method contribution appears plausible:** B is more explicit than A about issue structure, decision gates, comparator economics and reversal conditions.
2. **Research contribution is visible:** C supplies contemporaneous India EV, FAME II, Tesla capex/ramp and EU regulatory evidence.
3. **The core recommendation is robust across arms:** Germany prioritised conditionally; India factory deferred.
4. **The largest unresolved weakness is quantitative:** no arm can calculate investment returns without plant-level assumptions.
5. **The biggest benchmark risk is prompt reconstruction:** the original full case charge and exhibits were not in the working folder. This packet is a standardised reconstruction, so conclusions are limited to this pilot task.

## Next validation steps

- Re-run in three genuinely fresh sessions and capture model/version/settings.
- Have two raters score anonymised outputs against the rubric.
- Add a financial-model challenge with a separate, fully specified dataset so numerical correctness can be tested.
- Run all ten cases only after the protocol and case packets are frozen.
