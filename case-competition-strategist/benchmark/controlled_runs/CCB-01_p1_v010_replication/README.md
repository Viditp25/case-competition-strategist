# CCB-01 Tesla — v0.10.0 controlled replication setup

**Status:** frozen-input setup prepared; no isolated model runs or independent ratings are complete.

- Replication ID: `CCB-01-P1-R2-V010`
- Case: Tesla global expansion strategy.
- Provenance: P1.
- Historical cutoff: 20 April 2021.
- Arms: A baseline, B v0.10.0 skill, C v0.10.0 plus cutoff-controlled research and separate red-team review.
- Skill version frozen: 0.10.0.

## Inputs and execution

`frozen_inputs/` contains the case, task prompts, rubric, protocol, v0.10.0 `SKILL.md`, modular component specifications, contracts, schemas and relevant references. Verify `input_manifest.sha256` before each run.

Run A, B and C in three genuinely separate fresh contexts. A and B must not browse; C may use only sources published on or before 20 April 2021. Run the C reviewer in a fourth separate context. Preserve raw outputs, pre-review C draft and one revised C answer. Then blind the outputs and obtain two independent ratings per output.

## Current status

- Frozen inputs: prepared; manifest verification required before run.
- A: NOT_RUN.
- B: NOT_RUN.
- C: NOT_RUN.
- C reviewer: NOT_RUN.
- Independent ratings: 0/6.

This package does not claim an empirical performance result. Do not use the previous v0.9.1 pilot or shared-context exploratory outputs as controlled observations.
