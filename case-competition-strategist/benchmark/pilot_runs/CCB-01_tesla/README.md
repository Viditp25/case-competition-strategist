# Pilot Run — CCB-01 Tesla Global Expansion (cut-off: 20 April 2021)

## Purpose

Demonstrate the A/B/C run format on one case before the full 10-case evaluation. These are **pilot candidate outputs**, not a valid efficacy experiment or evidence that the skill improves performance.

## Candidate arms

- **Arm A — Base-like:** concise answer using the case prompt and general reasoning; no deliberate research process or external citations.
- **Arm B — Skill-like:** structured answer following the skill's decision, evidence, alternatives, feasibility, stakeholder and validation checks; no citations included in the answer.
- **Arm C — Full workflow-like:** evidence-backed answer using sources available by 20 April 2021 and a separate red-team checklist.

## Important validity limitation

All three candidates were drafted within one assistant conversation after web research had already been performed for Arm C. Therefore Arms A and B cannot be considered clean no-browsing/fresh-context controls: the shared conversation may contaminate them with research context. No separate model instance was available for the reviewer pass. The scoring is an **indicative self-review**, not independent blind human scoring. Do not report the score differences as proof of skill effectiveness.

A valid evaluation requires each arm to run in a fresh isolated context, with the same frozen model version and prompt, and outputs blind-scored by at least two independent evaluators. Use the full `run_protocol.md` before drawing performance conclusions.

## Information boundary

- Historical decision date: **20 April 2021**.
- Evidence dated after that date is excluded from Arm C's recommendation.
- No target price is supplied because the case packet lacks the inputs needed for an auditable valuation model.

## Contents

- `arm_A_base_like.md`
- `arm_B_skill_like.md`
- `arm_C_full_workflow_like.md`
- `indicative_scorecard.md`
- `reviewer_notes.md`
