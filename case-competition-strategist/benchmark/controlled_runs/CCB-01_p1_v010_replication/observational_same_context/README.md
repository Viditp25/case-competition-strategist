# CCB-01 v0.10.0 — completed observational candidate set

**Status:** Three candidate answers and a same-context internal red-team report have been prepared. They are useful for qualitative review and human scoring, but they are **not controlled A/B/C observations**.

## Why the status is limited

All three answers were generated within one existing conversation. This fails the protocol's fresh-context isolation requirement. The answers may have been influenced by context carried across runs. The A/B/C labels therefore describe intended input conditions only; they do not establish causal treatment effects.

## Files

- `A_baseline_candidate.md` — case-only, no external evidence intentionally introduced.
- `B_skill_candidate.md` — structured case-solving candidate using the v0.10.0 method, without external research.
- `C_research_candidate_final.md` — candidate with cutoff-controlled sources and a one-pass internal defect review.
- `C_internal_red_team_nonindependent.md` — self-review report; explicitly not an independent reviewer result.

## Blinded review

`../blind_review/` contains anonymised copies of the three candidate answers and a six-row CSV for two human raters. The mapping between blind IDs and intended conditions remains in `benchmark/replication_kit/admin/arm_key.csv`; do not provide that file to raters.

The answer bodies are unchanged apart from removing run-identifying headers. The source list in one answer may make the research condition inferable; complete blinding is therefore imperfect. Raters should score the substance, not guess the condition.

## Human ratings

- Two independent raters are preferred.
- If only one rater is available, record one set of ratings and leave R2 blank; do not report inter-rater reliability or a two-rater mean.
- Use `benchmark/common_rubric.md` and the CCB-01 overlay in `benchmark/case_overlays.md`.
- For each of the ten dimensions, enter an integer 0–4. Weighted points = weight × rating / 4.
- Record deductions separately and explain every 0, 1 or 4 with an exact section/claim.
- Do not reveal arm identity or compare answers until both raters have submitted.

## What can be concluded now

Nothing quantitative about whether the skill or research improved performance. The candidate set can reveal obvious defects and support human review, but scores from these same-context candidates must be labelled exploratory. A valid controlled replication still requires fresh A, B, C primary contexts and a separate fresh C reviewer context.
