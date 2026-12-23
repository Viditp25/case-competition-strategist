# Replication Kit — v0.3

This kit prepares the 30-output experiment (10 cases × 3 conditions). It does not claim those outputs have been run. The previous Tesla outputs remain pilot-only because they were not created in isolated contexts.

## Execution checklist

1. Freeze the case files, `SKILL.md`, references and rubrics. Create hashes with `sha256sum` (or your platform's equivalent) and store them in `admin/input_hashes.txt`.
2. For each case, open three separate new model sessions. Use the exact A/B/C prompts in `prompts/`; attach only what each prompt specifies.
3. Arm C uses one additional independent reviewer session and one revision. Preserve both drafts and reviewer notes.
4. Save raw answers as `CCB-01_A.md`, `CCB-01_B.md`, `CCB-01_C.md`, etc. Keep the raw directory private.
5. Run `python prepare_blind_pack.py --raw-dir raw_answers/ --out-dir blind_bundle/` to copy outputs under random IDs. Inspect the generated files for self-identification before sharing. Keep `admin/arm_key.csv` private.
6. Give raters only the blind bundle, case prompt, common rubric and applicable overlay. Never provide arm map, source of output, model settings or other arms.
7. Collect two independent rating rows per blind output in `blind_review/ratings_template.csv`.
8. Run `python evaluate_results.py --ratings ratings_completed.csv --out results/` to compute weighted scores, paired differences, per-cohort summaries and inter-rater agreement.

## Candidate input restrictions

- A: case packet + common task only.
- B: case packet + common task + skill and relevant references.
- C: same as B + external research restricted to cutoff + independent reviewer.
- Never include `admin/`, `reviewer_only/`, winner deck links, historical pilot outputs, or another arm's answer in candidate inputs.

## Analysis cautions

- 30 outputs × 2 raters = 60 score sheets for the first pass.
- P1/P2/P3 cohort results should be reported separately.
- One run per arm per case is exploratory. Repeat high-variance cases and run a held-out subset after skill revisions.
- A score increase is useful only if supported by fewer material errors or stronger decision quality, not just length or presentation polish.
