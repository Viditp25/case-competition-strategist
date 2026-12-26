# Changelog

## 0.16.0 — Executable polish, citation & action-title audits (26 December 2026)

- Upgraded `scripts/reconcile_deliverable.py` (stdlib-only, backward-compatible) to turn key rubric rules into **executable checks**: placeholder detection (`TODO`, `TBD`, `Lorem Ipsum`, `[Insert ...]`, `[XX]`), `Source: <Publisher> (<domain>), accessed <Mon YYYY>` format checking, automatic action-title + number scoring on `## Slide` / `## N.` headings, `--forbidden-terms` copy-paste residue scanning, and `--strict-polish` exit-1 gating.
- Updated `architecture/modules/knowledge/domain_activation.md` to route Sustainability/ESG cases to the triple-bottom-line overlay and cross-link the 6-domain audit matrix in `references/niche-playbooks.md`.
- Updated `SKILL.md` (still 80 lines), `VERSION`, `README.md`, `tests/test_package.py` (now runs an end-to-end functional test on `reconcile_deliverable.py` — 13/13 OK), and regenerated `MANIFEST.sha256`.
- Note: No controlled A/B/C model runs have been executed yet (`run_status.csv` remains `NOT_RUN`). No empirical performance claim is made.

## 0.15.0 — Red-team rubric, slide archetypes & 6-domain audit matrix (26 December 2026)

- Added `references/red-team-rubric.md`: 3-phase deck audit distilled cleanly from the uploaded `case-competition-deck.skill` critique framework (case-agnostic pass/fail gates including copy-paste template residue checks, 7 scored quality dimensions including the 20-point action-title + quantification audit, top 3–5 prioritized feedback format, and *"What NOT to Critique"* guardrails). Removed hardcoded 100-slide cap and "default to contrarian" mandates.
- Added `references/slide-archetypes.md`: compact 15-layout quick-picker (Hook, Exec Summary, Persistent Nav, Two-Chart Workhorse, MECE Filter, Eliminated Solutions 2×2, Symmetric Grid, Three-Scenario Projection, Sensitivity Matrix, Moneyshot Climax, Cost/Uplift Decomposition, Roadmap, Section-Closer, `RRRN` Close, Appendix TOC).
- Added **Quick Domain Audit Matrix (6 Core Case Types)** to `references/niche-playbooks.md` covering `Marketing / GTM`, `M&A / Finance`, `Operations / Supply Chain`, `Policy / Trade / IR`, `Social Impact / ESG`, and `Strategy / Market Entry`.
- Updated `SKILL.md` (still 80 lines), `competition_delivery_playbook.md`, `VERSION`, `README.md`, `tests/test_package.py`, and regenerated `MANIFEST.sha256`.
- Note: No controlled A/B/C model runs have been executed yet (`run_status.csv` remains `NOT_RUN`). No empirical performance claim is made.

## 0.14.0 — Deck craft, tool stack, practice casebook & guesstimate library release (26 December 2026)

*Consolidates approved v0.13.0 and v0.14.0 upgrades directly into `0.14.0`.*

- Added `references/practice-casebooks.md` linking 4 read-only shared Google Drive prep folders (**Postgrad**: 28 PDFs, **Undergrad**: 11 PDFs, **International Casebooks**: 37 PDFs, **Guesstimate Books**: `RCS GUESSTIMATE BOOK.pdf`) plus Unstop, Dare2Compete Archives, B-school events, company challenge repos, and HBR/IIMA Case Centre notes. Explicitly marks all items as **prep only** (never live-case evidence, zero copyrighted PDFs bundled in this MIT repo), notes duplicate/Studocu flags, and distills 5 original non-copyrighted methods: tailored 5-step issue-tree check (*MIT Sloan 2015*-inspired), ideation toolkit (De Bono's Six Hats, Reverse Brainstorming, SCAMPER; *180DC DDUC*-inspired), `RRRN` wrap-up (*Yale 2013*-inspired), industry one-pager orientation checklist (*IIMA/IIMB ICON/DTU*-inspired), and triple-bottom-line/ESG overlay (*NTU Sustainability*-inspired).
- Upgraded `references/tools-and-data.md` with: fixed `Source: <Publisher> (<domain>), accessed <Mon YYYY>` citation format, PDF-first & `"initiating coverage report" [company] pdf` search hacks, Google Scholar scope caveat, free consulting insight hubs (`Deloitte`, `BCG`, `McKinsey`, `EY`, `PwC`, `Bain`), and capability-aware optional AI/visual tool stack (**Elicit AI**, **NotebookLM**, **Napkin AI**, **Flourish**, **Flaticon**, and the **Quadrant Rule**).
- Added Candidate patterns `WP-23` (outline-only storyboard flow & public Eliminated Solutions matrix), `WP-24` (foreshadowing, symmetric comparison, double synthesis, moneyshot metric, `RRRN`), and `WP-25` (PDF-first, Initiating Coverage & industry one-pager orientation) to `architecture/modules/intelligence/winner_patterns.md`.
- Appended `v0.14.0 Deck Craft, Ideation & Research Addendum` to `architecture/modules/reasoning/case_solving_playbook.md`, added Section 12 (**Single-Slide Mode**, Quadrant Rule, polish sweep, `PRACTICE` directory) to `architecture/modules/execution/competition_delivery_playbook.md`, and updated `SKILL.md` (still ≤130 lines), `templates/evidence-ledger.md`, and `templates/presentation-storyboard.md`.
- Updated `VERSION`, `README.md`, `tests/test_package.py` (with `v0.14.0` assertions), and regenerated `MANIFEST.sha256`.
- Note: No controlled A/B/C model runs have been executed yet (`run_status.csv` remains `NOT_RUN`). No empirical performance claim is made.

## 0.12.0 — Open research library, scoping & citation hygiene release (25 December 2026)

- Added free, open official India and macro starter sources (`MOSPI`, `RBI`, `NITI Aayog`, `World Bank Open Data`, `IBEF Research`, `Invest India`) and consulting PoV sources (`McKinsey Insights`, `BCG`, `Bain`) to `references/tools-and-data.md`, alongside policy primary-document rules, triangulation-gap rules (`IBEF` vs. `Invest India`), unopened paywall rules (`Statista`/`Gartner`), forecast labeling (`est.` + forecaster), and fixed on-slide citation formatting (`Source: <Publisher>, <Year>`).
- Added `SM-01` (Evidence Level 3, organiser/180DC KMC-corroborated public briefing and open Research Library `https://shivam-research-library.vercel.app/`) to `references/winner-research-register.md` with explicit limitations: paid playbook NOT inspected or copied, Instagram (`@meet_.shivam`) NOT scraped, self-reported `"25+ wins"` excluded, possible ISB Policy Odyssey duplicate noted, and commercial bias noted.
- Added Candidate patterns `WP-20` (Narrow-scope wedge), `WP-21` (Triangulate & explain the gap), and `WP-22` (Citation & primary-document hygiene) to `architecture/modules/intelligence/winner_patterns.md`.
- Appended `v0.12.0 Evidence, Scoping & Citation Hygiene Addendum` to `architecture/modules/reasoning/case_solving_playbook.md` (Phases 1, 3, 8 & 10) and added 4 citation-hygiene checkboxes to `templates/evidence-ledger.md`.
- Updated `README.md` to plain-English `v0.12.0` with HTML `<img>` badges, Mermaid workflow diagram, multi-tool install table, 3 copy-paste prompts (`AUTO`, `RED TEAM`, `PRACTICE`), honest `NOT_RUN` limitation note, and collapsible `<details>` developer section.
- Updated `VERSION`, `tests/test_package.py` (with `v0.12.0` assertions for `MOSPI` and `SM-01`), and regenerated `MANIFEST.sha256`.
- Note: No controlled A/B/C model runs have been executed yet (`run_status.csv` remains `NOT_RUN`). No empirical performance claim is made.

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
