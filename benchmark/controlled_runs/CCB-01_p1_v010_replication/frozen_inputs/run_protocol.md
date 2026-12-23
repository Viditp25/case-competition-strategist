# Controlled Evaluation Protocol — v0.2

## 1. Questions

1. Does the portable skill improve case-solving quality over a base model?
2. Does source-grounded research add value beyond the skill alone?
3. Does a separate red-team review produce measurable improvements without introducing new errors?

The A/B/C comparison measures the combined contribution of process, tools and review; it does not independently identify each component. Add Arm D (base + browsing) if separate tool attribution is required.

## 2. Conditions

| Arm | Inputs | Tools | Reviewer |
|---|---|---|---|
| A — Base | Case packet + common output schema | No browsing, no skill | None |
| B — Skill | Same case packet + master skill + relevant references + common output schema | No browsing | Skill's own quality gate only |
| C — Full workflow | Same case packet + skill + common output schema | Research allowed, strict case cutoff | Separate reviewer context; one revision |

Same primary model/version and settings should be used across A/B/C. Record any platform capability differences.

## 3. Isolation and contamination controls

- Start a genuinely fresh chat/context for every primary output. Never run A, B and C sequentially in one context.
- For Arm C, red-team review must run in a separate fresh context from the primary draft.
- Do not include prior pilot outputs, previous arm outputs, winner decks, solution images or retrospective outcomes in candidate inputs.
- A/B must be instructed not to browse and not to introduce external company facts not contained in the case packet. The model's latent pretraining knowledge cannot be fully controlled; flag claims not traceable to the packet.
- C may research only sources available by the case's cutoff. Exclude post-cutoff published winner decks and later company outcomes. If a winner solution is discovered, log contamination and rerun with that URL excluded.
- P2/P3 packets are reconstructions/adaptations. Candidate must treat them as the full supplied task for this exercise, but must not claim access to missing original exhibits or infer hidden facts.

## 4. Output schema and primary-answer controls

Every arm should use the exact same required sections, output format, primary-answer word/token budget and time limit. Recommended maximum: 2,500 words excluding source notes and appendices. If platform token limits differ, record them.

1. Executive recommendation (≤180 words).
2. Decision, decision-maker, objective, constraints and cutoff.
3. Diagnosis: 3–5 ranked hypotheses, supporting evidence and confidence.
4. At least 2 credible alternatives and decision matrix.
5. Recommendation and why it beats alternatives.
6. Quantitative/impact model, formulae, assumptions, sensitivities and data gaps.
7. Implementation plan with phases, owners, dependencies, milestones and pilot/stop gates.
8. Stakeholder, ethical and risk map.
9. KPI dashboard with baseline method, target method, owner and cadence.
10. 6–8-slide storyboard with action titles.
11. Five likely judge questions and concise answers.
12. Assumption/evidence-gap register.

If case-specific instructions conflict, follow the case file and log the conflict.

## 5. Arm C reviewer independence

Give the reviewer: frozen case packet, primary draft, source list, cutoff and common rubric. Do not tell it this is Arm C, do not provide other arms, and do not ask it to rewrite the whole answer. Ask for a ranked defect report covering facts, citations, cutoff compliance, arithmetic, causal logic, alternatives, feasibility, stakeholder risks, rubric coverage and judge questions. The primary model receives the review report and may revise once. Preserve both pre-review and final versions.

## 6. Blinding and scoring

- Use the random output IDs in `replication_kit/admin/arm_key.csv`; never give that file to raters.
- The blind package should expose only case ID, random output ID and final answer. Remove arm names and model/session notes from the file wrapper, but do not edit the answer's substance.
- Two human evaluators independently score all outputs using the fixed common rubric and case overlay. At least one should have strategy/case-comp experience. CCB-10 should have a health-systems-informed evaluator; CCB-09 should have a sustainable-finance evaluator.
- Do not show the raters each other's scores or arm identities. If raw scores differ by >10 points or a dimension by >1 rating level, adjudicate after independent scoring.
- Compute inter-rater agreement and mean absolute rating difference. If agreement is weak, retrain/calibrate raters and rescore a sample before interpreting A/B/C differences.

## 7. Primary and secondary metrics

Primary: paired case-level net score differences A→B and B→C, with mean and median. Report raw score and deductions separately.

Secondary: dimensions, unsupported material claims, cutoff violations, fabricated/incorrect citations, arithmetic errors, invented rules, rubric omissions, implementation gaps, stakeholder omissions, Q&A readiness, time, tokens, research cost and reviewer cost.

## 8. Analysis

- Show all case-level A/B/C results; do not report only aggregate averages.
- Report P1, P2 and P3 cohorts separately. P3 is a stress-test cohort, not a direct historical case prompt cohort.
- With only one run per arm per case, ten cases and two raters, treat confidence intervals as exploratory; do not make statistical superiority claims.
- Repeat at least five high-variance cases with multiple independent runs per arm before stronger product claims.
- Check score deltas against error counts and word count. A longer response is not an improvement by itself.
- Analyse recurring defects, update the skill, and test changes against a held-out case subset.

## 9. Run order

1. Freeze skill version, case pack and rubrics; create SHA-256 manifest.
2. Run all A cases in separate fresh contexts.
3. Run all B cases in separate fresh contexts.
4. Run all C primary cases and separate reviewers; allow one revision.
5. Save raw outputs and source lists. Do not overwrite original drafts.
6. Blind using random output IDs.
7. Obtain two independent ratings and adjudicate threshold conflicts.
8. Run `evaluate_results.py` on locked ratings.
9. Document failure patterns; update skill version only after analysis.
10. Rerun a held-out subset to check regression.

## 10. Validity warnings

- Existing CCB-01 Tesla pilot and same-conversation rerun are exploratory only; neither counts as a fresh-context replication.
- P2 cases lack full original case packets; P3 cases are adapted tasks. Do not describe this as ten original official case briefs.
- Winning decks and subsequent outcomes are holdout reference material, not answer keys.
- Ten hand-selected cases are a pilot corpus, not a representative sample of all industries or competitions.
