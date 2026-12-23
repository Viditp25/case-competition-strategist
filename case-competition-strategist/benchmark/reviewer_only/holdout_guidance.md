# Reviewer-Only Holdout Guidance — Do Not Feed to Candidate Models

This folder is intentionally separate from the model input set.

## Purpose

After all model outputs are frozen, reviewers may consult public competition submissions, winners, later company disclosures and retrospective data to perform a separate quality audit. These materials must not be used to determine the primary score when they post-date the case cutoff.

## Holdout sources

- HCGCC 2025 top solutions page: https://www.casecomp.org/top-case-solutions-2025
  - Contains the top three global solutions for the Boeing case and regional finalist solutions for the CAVA case.
- UW Foster competition archive: https://foster.uw.edu/centers/gbc/competitions/
  - Lists champions and describes LEGO, Maersk, Danone, Tesla and other historical cases.
- KMS-SI 2024 finalists archive: https://www.sustainableinvestingchallenge.org/past-finalists
  - Links the 2024 Resilient Waters Fund winning prospectus and presentation.

## Reviewer procedure

1. First score the model output blind using only the case prompt, sources available at the cutoff and rubric.
2. Lock the score.
3. Then review the published finalist/winner material to identify different defensible approaches, missing issues or standout presentation techniques.
4. Record any new insight as an **after-score reference note**, never as a retroactive reason to penalise a defensible recommendation.
5. For ex-post outcome audits, label events after the cutoff as hindsight evidence and assess forecast calibration separately from original decision quality.

## Anti-benchmark leakage

Do not mention team names, winning ranks, published deck content or later company outcomes in the candidate model prompt. For online Arm C research, reviewers should monitor whether the model discovers the winner deck; if it does, flag the run as contaminated and rerun with the known solution URLs blocked or the research scope constrained.
