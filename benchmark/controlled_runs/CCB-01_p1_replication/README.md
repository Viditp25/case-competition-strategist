# CCB-01 Tesla — P1 controlled replication setup

**Status:** setup and input freeze prepared; no fresh-context model runs have been completed in this workspace.

## Frozen task

- Case: CCB-01 Tesla: Global Expansion Strategy.
- Provenance: P1 — official student charge publicly accessible.
- Historical information cutoff: 20 April 2021.
- Primary comparison: A (base, no browsing), B (skill, no browsing), C (skill + cutoff-controlled research + separate red-team review).
- Common rubric: `benchmark/common_rubric.md`.
- Case overlay: Tesla section in `benchmark/case_overlays.md`.

## Frozen inputs

The `frozen_inputs/` folder contains exact copies of the case packet, common task, A/B/C prompts, master skill, relevant references, rubric, overlay and protocol. `input_manifest.sha256` records their SHA-256 hashes. Do not modify these files during the run. If any input must change, create a new replication ID and freeze a new manifest.

## Run procedure

1. Start three genuinely separate fresh model contexts, one per arm. Do not run arms sequentially in one chat.
2. Use the corresponding arm prompt and only the files listed in that prompt. A and B must not browse. C may use only sources published on or before 20 April 2021.
3. Record model/provider/version, date, settings, input hashes, word count, time, browsing status and any deviations in `run_records/run_log.csv`.
4. For C, create the red-team review in a fourth fresh context. Preserve the pre-review draft, defect report and one revised final answer.
5. Save outputs in `raw_outputs/` without overwriting. Do not place the private arm key in the blind-review bundle.
6. Blind outputs and obtain two independent human ratings. Lock ratings before unblinding.

## Isolation warning

The current assistant conversation cannot honestly serve as three independent fresh contexts. Therefore this setup does not mark any arm as run. The next execution step is to launch each arm separately in the target model environment and preserve raw outputs.
