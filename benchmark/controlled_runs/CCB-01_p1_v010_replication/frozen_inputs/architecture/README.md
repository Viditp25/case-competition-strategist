# Modular Architecture — operational v0.10

## Architectural decision
The system consists of five independently specified and testable components coordinated by a thin portable orchestrator (`SKILL.md`). Each component owns its own procedures, inputs, outputs, quality gates and tests. The master file defines activation, shared safety/compliance rules and runtime order; it must not become a monolithic knowledge store or evaluation database.

## Components

| Component | Owns | Does not own | Specification |
|---|---|---|---|
| Knowledge | Source-backed business, industry, competition and method knowledge | Case recommendations | [Knowledge](modules/knowledge/README.md) |
| Reasoning | Decision framing, diagnosis, options, economics and recommendation | Persistent winner memory or source corpus | [Reasoning](modules/reasoning/README.md) |
| Intelligence | Evidence-weighted patterns from winners, feedback and benchmark defects | Universal winner formulas or hidden-test tuning | [Intelligence](modules/intelligence/README.md) |
| Execution | Intake, workflow, templates, deliverable generation and packaging | Strategic correctness | [Execution](modules/execution/README.md) |
| Evaluation | Benchmarks, blind review, metrics, regression and release gates | Candidate output modification | [Evaluation](modules/evaluation/README.md) |

## Runtime flow
Execution locks the brief → Knowledge retrieves cutoff-compliant evidence → Reasoning diagnoses and compares options → Intelligence supplies scoped patterns for challenge → Reasoning red-teams and freezes strategy → Execution renders deliverables → Evaluation tests and records defects.

## Shared contracts
See `component_contracts.md` and `schemas/`. All module exchanges carry schema/project version, case ID, case cutoff, input references, provenance and uncertainty. Schema changes require a versioned migration note.

## Change control
A change request names its owning component, behavior change, expected benefit, regression risks, tests, holdout cases and rollback condition. Cross-component changes require explicit contract updates. No automatic self-modification from a single case or user session.

## Migration status
- Execution templates and Knowledge references are externalised from the master workflow.
- Reasoning remains fully documented in the master skill for compatibility and is independently specified here.
- Intelligence lifecycle and Evaluation protocol are separately specified.
- This release establishes operational module specs and static/package tests; it does **not** claim independent empirical validation of strategy quality.
