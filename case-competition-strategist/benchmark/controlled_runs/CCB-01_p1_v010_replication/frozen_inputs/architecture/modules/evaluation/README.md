# Evaluation component — operational specification

**Component ID:** EVA-01  
**Role:** Determine whether a version is better using reproducible, rubric-aligned evidence. It is independent of the component being evaluated.

## Inputs
- Frozen skill version, prompts, case inputs and input hashes.
- Competition rules, common rubric and case-specific scoring overlays.
- Candidate outputs, independent ratings, defect labels and run metadata.
- Holdout policy and predeclared primary/secondary metrics.

## Evaluation layers
1. **Package tests:** required files, schemas, links, version metadata and reproducible build.
2. **Module tests:** Knowledge, Reasoning, Intelligence and Execution contracts.
3. **Case tests:** frozen cases with explicit rules, rubric and cutoff.
4. **Human blind review:** independent raters score anonymised outputs without arm identity.
5. **Regression tests:** ensure improvements do not damage compliance, accuracy, feasibility or output fit.

## Workflow

## Experimental protocol
- Freeze skill version, prompts, case inputs, tools policy and scoring rubric; hash all inputs.
- Compare baseline model, skill-only and skill-plus-tools/review conditions only when each condition is clearly defined.
- Run each arm in genuinely separate fresh contexts with identical primary task constraints.
- Record model/version, date, tools, latency, token/cost if available, failures and deviations.
- Keep arm mapping separate from reviewers. Randomise output order and anonymise labels.
- Obtain at least two independent ratings per output; adjudicate material disagreement without erasing original ratings.
- Analyse paired case deltas, dimension scores, factual/numerical/compliance defects and inter-rater agreement.
- Report P1, P2 and P3 cohorts separately; never pool them without qualification.
- Do not count exploratory shared-context outputs as controlled observations.

## Quality gates

## Release gates
A release may be called **validated improvement** only if:
- Package and module tests pass.
- No critical competition-rule or fabricated-evidence regression is present.
- The predeclared primary metric improves by the predeclared threshold on an adequate, relevant test set.
- Critical secondary dimensions do not materially regress.
- Rater agreement and uncertainty are reported.
- Holdout cases were not used for tuning.

If controlled runs or independent ratings are missing, label the release `development`, `candidate` or `unvalidated`; do not claim empirical superiority.

## Output
Versioned evaluation report with protocol, hashes, sample sizes, exclusions, dimension results, defects, uncertainty, rater agreement, limitations and release recommendation.

## Independent tests
- Reproducibility: a second operator can repeat the run.
- Blindness: reviewers cannot infer arm identity from metadata.
- Completeness: missing runs are visible, not imputed.
- Cohort integrity: P1/P2/P3 remain separate.
- Regression: all critical historical defects are rechecked.
