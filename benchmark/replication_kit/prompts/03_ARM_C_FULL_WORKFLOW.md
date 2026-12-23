# Arm C — modular skill + cutoff-controlled research + independent red-team

## Primary model run

Use a genuinely fresh model context. Attach the selected case file, `00_COMMON_TASK.md`, master `SKILL.md`, the complete `architecture/` folder (five component specifications and detailed playbooks), and relevant references. Use web/public research tools. Only rely on external material published on or before the case's cutoff. For each material claim, capture source title, publisher, publication date, URL and the specific fact it supports. Do not use winner decks, finalist solutions, later company outcomes or post-cutoff reports as answer evidence. If any such source is found, exclude it and log it as a contamination risk. The task prompt may be a later archive summary for P2/P3; that supplied prompt is the evaluation task, not evidence about the historical company situation.

Create the full primary answer using `00_COMMON_TASK.md`. Preserve the source ledger and assumptions. Do not ask another model to review in this context. Save this as the pre-review draft.

## Separate reviewer context

Open a second genuinely fresh context. Give it only: the same case file, `00_COMMON_TASK.md`, the draft, its source ledger, the cutoff and common rubric/overlay. Do not identify this as a particular arm and do not provide other outputs. Ask the reviewer to list and rank defects only (factual/source/cutoff, arithmetic, causal logic, alternatives, feasibility, risk, stakeholder, rubric and judge challenge). It must not rewrite the entire answer.

## One revision

Return the defect report to the primary context and permit one revision. Preserve the pre-review draft, reviewer report and final version. Log reviewer time/tokens separately. The primary answer word budget remains identical to the other arms; reviewer work is additional and must be reported as such.
