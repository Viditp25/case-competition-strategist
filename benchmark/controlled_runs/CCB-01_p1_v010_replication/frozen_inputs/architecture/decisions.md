# Architecture Decision Records

## ADR-001 — Five separately testable components

- **Status:** Accepted, 16 December 2026.
- **Decision:** Preserve Knowledge, Reasoning, Intelligence, Execution and Evaluation as separate components, coordinated by a thin orchestrator.
- **Reason:** Prevent a monolithic `SKILL.md`; make ownership, interfaces, testing and change attribution explicit.
- **Consequences:** The master skill becomes an entry point/router over time. Existing content is not split until contracts and regression tests are ready. The platform can implement the same contracts independently of the portable skill.

## ADR-002 — Evaluation holdouts cannot train the Intelligence module

- **Status:** Accepted, 16 December 2026.
- **Decision:** Cases and winning artifacts designated as holdouts stay outside pattern derivation and candidate prompts until evaluation is locked.
- **Reason:** Prevent leakage and inflated estimates of skill quality.
- **Consequences:** Intelligence needs a provenance and eligibility field for every artifact; Evaluation controls holdout access.
