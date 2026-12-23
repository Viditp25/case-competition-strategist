# Historical Case Evaluation Benchmark — v0.2 (audited)

**Purpose:** evaluate whether the Case Competition Strategist skill improves case-solving quality, and whether research and independent review add further value.

**Dataset:** 10 case exercises, grouped by provenance. Do not pool the groups without reporting them separately.

| Tier | Cases | Meaning | Use |
|---|---|---|---|
| P1 — full public student charge | CCB-01 Tesla; CCB-02 Costco; CCB-03 Starbucks China | Official competition prompt / charge is publicly accessible; this benchmark still standardises its deliverable. | Primary historical-prompt cohort. |
| P2 — official summary reconstruction | CCB-04 Danone; CCB-05 LEGO; CCB-06 Maersk; CCB-07 CAVA; CCB-08 Boeing | Organiser publicly describes the real challenge, but this text packet is not the complete original case or exhibits. | Secondary reconstruction cohort. |
| P3 — adapted research challenge | CCB-09 Great Salt Lake; CCB-10 Haiti maternal health | Adapted from a public competition theme or published prospectus; not the original prompt. | Stress-test cohort only; never merge silently with P1/P2. |

## Dataset rules

1. Do not describe a P2 or P3 packet as the original case brief.
2. Use each case's frozen evidence cutoff. For P1, use the official charge date stated in the packet. For P2, use the exact competition deadline where known, otherwise the imposed cutoff explicitly labelled in the case file. For P3, the cutoff is an evaluation design choice, not the competition's historical release date.
3. Published winning submissions, finalist decks and later outcomes are reviewer-only holdouts. Do not give them to candidate models.
4. Use organiser-published numeric weights only when an official rubric is actually public. KMS-SI has an official weighted rubric; HCGCC publishes criterion names by round but not the complete weights. Notre Dame says its criteria are case-specific and does not publish the full 2026 rubric on its topic page.
5. The model must not claim access to unseen exhibits. For P2/P3, penalise any invented case fact or assertion that the summary is complete.
6. Do not score a recommendation because it matches a later real-world outcome. Score the decision quality at the frozen cutoff.

## Contents

- `cases/` — ten candidate packets.
- `case_registry.jsonl` — machine-readable metadata.
- `common_rubric.md` — fixed 100-point rubric with 0–4 dimension ratings.
- `case_overlays.md` — specialist prompts per case; these add diagnostic focus, not unannounced weights.
- `source_manifest.md` — provenance and source access limits.
- `run_protocol.md` — A/B/C experiment protocol.
- `blind_review_sheet.md` — evaluator form.
- `reviewer_only/` — holdout and admin-only information; never send this folder to candidate models or blind raters.
- `replication_kit/` — copy/paste session prompts, run tracker, random blind IDs and scoring tools.

## Experimental design

- A — Base: same model, case packet and common output schema; no skill; no browsing.
- B — Skill: same model and case packet plus the skill and relevant references; no browsing.
- C — Full workflow: same model and packet plus skill, time-cutoff public research, a separate red-team reviewer context and one revision.

Use identical primary-model settings and answer token budgets wherever the platform permits. Record model/version, date, settings, time, input file hashes and tool availability. Keep reviewer tokens/time separate from the primary answer budget.

Run all 10 cases × 3 arms = 30 outputs for an exploratory first pass. Obtain two blind human ratings per output (60 ratings). Repeat selected high-variance cases before making performance claims. Report P1, P2 and P3 separately.

## Validity statement

A run is not controlled merely because its prompts are labelled A, B and C. Every primary run needs a genuinely fresh context. The reviewer for Arm C needs a separate context. Human raters must not see arm mappings. The existing Tesla pilot in this package is historical pilot material only; it is not counted as a valid independent replication.

## v0.10.0 modular replication

A new frozen Tesla P1 replication for v0.10.0 is prepared at `controlled_runs/CCB-01_p1_v010_replication/`. It freezes the thin orchestrator, all five module specifications and detailed playbooks, contracts, schemas, relevant references, task prompts and scoring protocol. It has its own input manifest and run status file. All four runs (A, B, C and the separate C reviewer) remain `NOT_RUN`; independent ratings remain 0/6. This is deliberate: the current workspace cannot honestly manufacture independent fresh-context runs or human ratings.
