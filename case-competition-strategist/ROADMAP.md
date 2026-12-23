# Case Competition Strategist — Development Strategy

## Direction: Both portable skill and full platform

The portable skill is the methodology layer. The platform is the execution, collaboration, research, measurement and learning layer. Develop the skill first, but design its interfaces so it can later be called by the platform.

## Product thesis

A competition-aware decision system that:
- understands the exact competition and its constraints;
- diagnoses the real decision problem;
- activates the right specialist methods;
- builds evidence-backed and financially/operationally feasible options;
- challenges the preferred option independently;
- trains the team to communicate and defend it;
- improves through measurable evaluation against historical cases and real rubrics.

## Build order

1. Competitor benchmark and user workflow interviews.
2. Portable skill v1 with rubric-aware gates and evidence ledger.
3. Historical-case evaluation harness.
4. MVP platform for intake, research, analysis, review and output.
5. Winner intelligence database and niche-specific knowledge modules.
6. Team collaboration, practice studio and learning analytics.
7. Pilot, blind evaluation and evidence-based iteration.

## Non-goals for the first MVP

- Building a competition listing marketplace.
- Building a full presentation editor.
- Replacing all human research or expert judgement.
- Claiming a guaranteed win or “best in the world” status.
- Training a foundation model before proving that orchestration, evidence quality and evaluation cannot solve the problem.

## Key product decisions

- Use actual competition rubrics whenever supplied; internal scorecards are fallback only.
- Distinguish case facts, external facts, assumptions, estimates, inferences and recommendations.
- Preserve source provenance and publication dates.
- Use niche playbooks as modular overlays, not rigid templates.
- Keep the portable skill model-agnostic and capability-aware.
- Use parallel agents only for tasks that can be independently reviewed; retain one accountable synthesis process.
- Evaluate outputs blindly against real rubrics and expert-reviewed criteria.

## First milestone definition of done

A skill version is ready for historical-case testing when it can, without manual prompt patching:
1. extract competition rules and AI restrictions;
2. identify output format and rubric criteria;
3. classify primary and secondary case archetypes with confidence;
4. produce a hypothesis-led issue tree and evidence plan;
5. compare at least three credible options when appropriate;
6. test financial, operational, customer and stakeholder feasibility;
7. produce implementation plan and measurable KPIs;
8. conduct an independent red-team review;
9. generate a rubric-mapped presentation/storyline and Q&A bank;
10. disclose unresolved assumptions and evidence gaps.


## Stage 0.5 — Deep competitor teardown (completed as public research)
- Completed a public-surface teardown of CaseEdge.in, Finalist, CaseComp HQ, Management Consultant B1 and the separate Case Edge.com interview-prep product.
- Added explicit evidence labels (observed, documented, not tested, not verified, self-reported).
- Added a capability matrix and translated findings into Skill v1 and Platform MVP requirements.
- Identified a provenance-concealment evaluation anti-pattern in a competitor skill; our system will preserve source attribution.
- Remaining validation: hands-on same-case testing of competitor products.

## Immediate next stage — Evaluation harness + 10-case benchmark pack
- Build fixed case packets with prompts, exhibits, competition rules and rubrics.
- Compare base model vs portable skill vs skill + tools + independent review.
- Blind-score with rubric-aligned criteria; log factual, numerical, compliance and reasoning failures.
- Revise Skill v1 only after the benchmark exposes repeatable failure patterns.


## Stage 1.5 — Historical evaluation benchmark v0.1 (built)
- Created 10 cases across expansion, brand strategy, geopolitical risk, AI, supply-chain strategy, corporate renewal, impact finance and public health.
- Provenance-labelled every case: P1 full public charge, P2 official summary reconstruction, P3 adapted challenge.
- Added a fixed 100-point common rubric, case-specific overlays, a blind-review sheet and controlled A/B/C protocol.
- Reserved published winner materials and later outcomes for reviewer-only post-score analysis.
- Next: run 30 controlled outputs, blind-score them, analyse recurring errors and revise the skill based on measured failure patterns.


## Stage 1.6 — First pilot run (completed as a format test; not controlled)
- Drafted Tesla CCB-01 candidate outputs for base-like, skill-like and research-plus-review-like conditions.
- Applied the 100-point rubric and identified missing data needed for a full valuation (factory capex, capacity, ramp, ASP, contribution margin and valuation assumptions).
- Found an important evaluation limitation: candidate arms drafted in one conversation are not isolated controls, and a self-scored review is not independent blind scoring.
- Next: rerun the Tesla case in three fresh contexts, then expand to the remaining nine cases; use at least two independent evaluators.

## Evaluation status update — CCB-01 Tesla

- Completed a structured three-arm pilot: baseline, skill-only, and skill + contemporaneous research + red-team.
- Provisional self-review: 53/100, 74/100 and 87/100 respectively. These are not blind or independent scores.
- The original complete case charge/exhibits were not present in the working folder; a reconstructed, frozen case packet was used and clearly labelled.
- Before expanding to the remaining nine cases, replicate the pilot in genuinely fresh model sessions and obtain at least two independent blind raters.


## Stage 1.7 — Benchmark audit and experiment operations (completed)
- Audited case provenance into P1 (full public charges), P2 (official summaries) and P3 (adapted challenges); separated cohort reporting.
- Corrected HCGCC 2025 CAVA and Boeing cutoffs to official submission deadlines (29 Oct and 23 Nov 2025 respectively).
- Strengthened scoring from vague proportional anchors to a 0–4 dimension rating mapped to fixed 100-point weights.
- Built copy/paste fresh-session prompts for A/B/C and a separate red-team context; generated random blind IDs, admin key, run tracker and two-rater rating template.
- Added a standard-library analysis script for arm summaries, paired case deltas, cohort results and inter-rater agreement.
- Status: experiment is ready to execute, but no genuinely isolated A/B/C model runs or independent human ratings have been completed in this stage. Existing Tesla pilot remains pilot-only.

## Immediate next step — controlled execution
1. Execute all 30 runs in fresh contexts using `benchmark/replication_kit/prompts/`.
2. Obtain two independent blind raters per output (60 rating sheets).
3. Run `evaluate_results.py`; inspect paired deltas and error counts by provenance cohort.
4. Repeat high-variance cases and update the skill only after a recurring failure pattern is demonstrated.

## Exploratory execution update — 16 December 2026

Two additional P1 cases have candidate A/B/C-style outputs:

- CCB-02 Costco: Brazil-first feasibility process, UAE as the lower-friction fallback, India deferred pending legal classification and sourcing design.
- CCB-03 Starbucks China: accessible-premium positioning, direct operation as the turnaround default, minority strategic partner only if capability-gated.

Both include cutoff-controlled Arm C research, internal red-team notes and explicit evidence gaps. They were created in a shared context, not in independent fresh model sessions. They are not part of the controlled dataset and have no independent human ratings.

### Immediate next steps

1. Complete CCB-01/02/03 P1 case packets and source manifests; verify every citation's publication date against the cutoff.
2. Run the actual A/B/C protocol in three independent fresh sessions per case, plus a separate Arm C reviewer session.
3. Blind and obtain two human ratings per output before computing arm comparisons.
4. Only after P1 replication, proceed to P2 and P3 cohorts.


## Stage 1.8 — v0.9 baseline audit and package repair (16 December 2026)
- Retrieved and inspected the actual `case_competition_skill_v0.9.zip` archive.
- Found a release metadata mismatch: README labelled the package 0.8 despite the v0.9 archive name.
- Found four missing templates referenced by SKILL.md: case intake, evidence ledger, judge scorecard and presentation storyboard.
- Produced v0.9.1 as a packaging/integrity repair; the core methodology is preserved.
- Added a package validator for required assets and local Markdown links.
- Benchmark status is unchanged: controlled independent A/B/C runs and two human ratings per output are still pending. Shared-context exploratory runs are not controlled evidence.

## Immediate next stage — validate methodology, not add bulk
1. Run `validate_package.py` and resolve any broken links.
2. Run the controlled P1 replication for CCB-01, CCB-02 and CCB-03 in isolated sessions.
3. Obtain two independent blind ratings per output and analyse disagreement.
4. Review repeated error patterns before editing core SKILL.md.
5. Only then decide whether the next release is a methodology upgrade (v0.10) or a stable v1.0 candidate.

## Stage 1.9 — Modular architecture and first controlled replication setup (in progress)

- Accepted the five-component architecture: Knowledge, Reasoning, Intelligence, Execution and Evaluation.
- Added component contracts, module ownership boundaries, architecture decision records and a module-level test plan.
- Added a missing `references/tools-and-data.md` dependency referenced by the master skill.
- Added a frozen-input setup for the first P1 Tesla replication (CCB-01-P1-R1), including A/B/C prompts, input hashes, freeze record and run log.
- No fresh-context model outputs or independent ratings are claimed. The next action is to execute A/B/C in separate sessions, then run the independent C reviewer and blind rating workflow.

### Exit criteria

1. Component contracts reviewed and accepted.
2. CCB-01 frozen input manifest verifies before each run.
3. A, B and C each run in genuinely separate contexts with identical primary output constraints.
4. Arm C reviewer runs in a separate context and only one revision is made.
5. Two independent human ratings are collected for each final output before arm unblinding.
6. Findings are recorded as component-specific change requests; no module is modified merely to improve a visible benchmark answer.


## Stage 2.0 — Modular operational release (v0.10.0)

- Published independent operational specifications for Knowledge, Reasoning, Intelligence, Execution and Evaluation.
- Established the master skill as orchestrator and defined the runtime handoffs and module boundaries.
- Preserved the existing case-solving method and benchmark assets for backward compatibility.
- Added explicit module-level quality gates and independent tests.
- Package completeness is testable; strategic performance remains unvalidated pending isolated model runs and independent blind ratings.

### Next validation gate
1. Run the static package/schema/link tests.
2. Execute CCB-01 A/B/C in isolated fresh contexts using the frozen inputs.
3. Run the Arm C reviewer separately and obtain two independent blind ratings per final output.
4. Repeat across CCB-02 and CCB-03 before making claims about P1 performance.
5. Use observed, recurring defects to create component-specific change requests; retain holdout cases.
