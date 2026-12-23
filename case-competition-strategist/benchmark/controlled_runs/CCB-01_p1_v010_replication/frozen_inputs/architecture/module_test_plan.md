# Module Test Plan — v0.10.0

| Module | Unit tests | Integration tests | Release-blocking failures |
|---|---|---|---|
| Knowledge | Source metadata completeness; date/cutoff filter; duplicate/conflict handling; retrieval relevance | Correct evidence bundle for each case archetype | Post-cutoff material included as evidence; material claim lacks traceable source |
| Reasoning | Fact/assumption/inference separation; issue-tree coverage; option credibility; formula checks | Recommendation remains traceable to evidence and constraints | Invented case facts; arithmetic error affecting decision; recommendation contradicts stated criteria |
| Intelligence | Pattern provenance; confidence calibration; counterexample capture; bias labels | Pattern transfer to a held-out case in a different context | Winner anecdote promoted as universal rule; holdout leakage; unsupported causal claim |
| Execution | Template completeness; output schema validation; word/slide limits; file integrity | Analysis-to-deliverable traceability; no content loss in rendering | Missing required deliverable; formatting step introduces unsupported claims; broken artifact |
| Evaluation | Hash verification; blind-ID separation; scoring calculations; missing-data handling | End-to-end A/B/C run audit and rater workflow | Arm identity leaked before ratings lock; fabricated/missing run counted; invalid cohort pooling |

## Cross-module regression suite

Use at least one P1 case for each major case archetype and one held-out case after any Reasoning or Intelligence change. Keep case packet, cutoff, output schema and model settings fixed when comparing versions. Record model/provider changes separately from skill changes. Never tune on the holdout.

## Promotion gates

- **Draft:** component contract and unit tests exist.
- **Candidate:** module tests pass and at least one integration test passes.
- **Validated:** blind held-out evaluation shows no critical regression and a measurable benefit on its target metric.
- **Production:** repeatable results across multiple cases, two independent raters per output, documented uncertainty and rollback path.

## Current release evidence

v0.10.0 passes package, local-link, JSON parsing and frozen-input integrity checks. Its empirical strategy-quality validation remains pending. See `benchmark/controlled_runs/CCB-01_p1_v010_replication/` for the v0.10.0 replication setup and exact run status.
