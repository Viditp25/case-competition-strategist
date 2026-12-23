# Changelog

## 0.11.0 — Codex runtime, helper scripts & Indian case-comp intelligence candidate release (22 December 2026)

- Added `agents/openai.yaml` with Codex display metadata and `allow_implicit_invocation: true`.
- Added three stdlib-only helper scripts in `scripts/`:
  - `scripts/init_case_workspace.py` (scaffolds a clean case working directory from `templates/`).
  - `scripts/check_evidence_ledger.py` (validates ledger columns, IDs, types, locators, dates, and statuses).
  - `scripts/reconcile_deliverable.py` (cross-checks draft evidence IDs, word/slide limits, and repeated figures).
- Tightened `SKILL.md` with negative trigger exclusions, a live-case fast path (excluding `benchmark/`, `ROADMAP.md`, and `architecture/schemas/` during live solving), helper-script references, and resolved the option-count rule (`WP-03`: default 3 credible options compared; narrow recommended output to 1–2 Hero Solutions unless brief mandates multi-vertical/phased coverage; 2 options only for strictly binary prompts).
- Upgraded `architecture/modules/knowledge/domain_activation.md` from an 8-line stub to a decision-problem routing table.
- Added 7 verified/attributed YouTube winner-account entries (`YT-01`–`YT-07`, Evidence Level 3–4, noting missing timestamps, missing rubric weights, and omitted source #8) to `references/winner-research-register.md`, plus rejected/unverified claims (including the Chai Bazar unit-math error: `10,000 × ₹400/mo = ₹40 lakh/mo = ₹4.8 Cr/yr`, not ₹4 Cr/yr).
- Added Candidate patterns `WP-13`–`WP-19` to `architecture/modules/intelligence/winner_patterns.md` and integrated conditional workflow checks into `case_solving_playbook.md`, `competition_delivery_playbook.md`, `templates/case-intake.md`, and `templates/presentation-storyboard.md`.
- Upgraded `validate_package.py` to check `SKILL.md` frontmatter, line count, and `MANIFEST.sha256` drift; expanded `tests/test_package.py`; regenerated `MANIFEST.sha256`.
- Note: No controlled A/B/C model runs have been executed yet (`run_status.csv` remains `NOT_RUN`). No empirical performance claim is made.

## Unreleased candidate — combined winner-pattern package (17 December 2026)

- Added `architecture/modules/intelligence/winner_patterns.md`: 12 candidate winner patterns (WP-01 to WP-12), 6 niche triggers (NP-HC, NP-DPI, NP-STR, NP-OPS, NP-FIN, NP-SOC) and design decision ED-01 on emotional support. All use the Intelligence lifecycle (candidate → tested → approved).
- Added `references/winner-research-register.md`: source register of organiser rules, winner accounts and generic guides, with confidence levels and rejected claims.
- Updated routing in `SKILL.md` §4 to point to the candidate register, with a rule that candidates cannot override case facts or the rubric.
- VERSION left at 0.10.0 because this package is not released. Controlled A/B/C runs have not been executed, and no performance improvement is claimed.
- Open decisions recorded: option count (two vs. three); HSACC rubric weights to verify against official source; Stanford and Harvard winner material not yet found.

## 0.10.0 — Modular operational release (16 December 2026)

- Established Knowledge, Reasoning, Intelligence, Execution and Evaluation as separately specified components.
- Reduced the master `SKILL.md` to a thin 66-line entry point and orchestrator.
- Moved detailed case-solving, domain activation, delivery and learning procedures into their owning modules.
- Added independent module responsibilities, workflows, inputs/outputs, quality gates, failure handling and test cases.
- Retained shared module contracts and machine-readable JSON schemas.
- Preserved the v0.9 case-solving methodology, niche playbooks, templates and benchmark corpus.
- Added a new v0.10.0 Tesla P1 frozen replication, separate from the historical v0.9.1 baseline.
- Added six offline structural tests and strengthened package validation.
- No controlled A/B/C model runs or independent human ratings are claimed. This is a complete modular development release, not an empirically validated performance upgrade.

## 0.9.1 — Package integrity repair (16 December 2026)

- Corrected release metadata and added four missing referenced templates.
- Added package validation and SHA-256 manifest.
- Preserved core methodology; no benchmark completion or performance improvement claimed.

## v0.10.0 evaluation artifact update — 16 December 2026

- Added a CCB-01 Tesla observational candidate set for baseline-style, modular-method and cutoff-controlled research-assisted answers.
- Added a same-context internal defect report, anonymised review copies, human rating sheet and instructions.
- Preserved controlled run status as `NOT_RUN`: the candidate set was produced in one conversation and does not satisfy fresh-context isolation; the internal red-team review is not independent.
- No empirical skill-performance claim or human score has been added.
