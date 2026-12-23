# Competitor Benchmark — Case Competition Strategist

**Research date:** 16 December 2026  
**Scope:** Publicly accessible product pages, GitHub repositories, competition rules and published feature descriptions. This is desk research, not hands-on product testing. Feature gaps marked “not verified” must not be interpreted as proof of absence.

## 1. Market map

The market is not one category. It contains at least five adjacent categories:

1. **Case-solving coach:** guides a team from brief to recommendation and Q&A.
2. **Consulting knowledge skill:** packages frameworks, structured reasoning and industry knowledge for a general LLM.
3. **Competition preparation platform:** discovers competitions, provides practice cases, scores performance and tracks progress.
4. **Role-play / presentation trainer:** simulates customers, buyers or judges and coaches spoken performance.
5. **Competition administration platform:** handles registration, submissions, rubrics, judging and audit trails for organisers.

Our product direction spans categories 1–3 initially, with 4 as a high-value extension. We should not build category 5 unless institutional customers demand it.

## 2. Direct and adjacent competitors

| Product/project | Category | Publicly described strengths | Strategic lesson | Evidence |
|---|---|---|---|---|
| CaseEdge | Case-solving coach | Brief clue highlighting, manual issue-tree playground, MECE audit, framework critique, SCR recommendation scaffolding, risk tracker, quick financial math, Q&A checklists, structured deck export and gamified token economy | Active Socratic work and logic checks are more defensible than one-shot generation. Need to test quality of its MECE and financial validation, not just feature presence. | https://caseedge.in/ |
| Finalist by golash | Case-solving coach | Extracts problem/objectives/constraints/slide limits/deadline; generates research questions and prompts; source organisation; challenges storyline and slide titles; checks deck against judging criteria; judge-question practice | Strong lightweight workflow and coaching-not-ghostwriting positioning. We need stronger evidence management, domain diagnosis, feasibility and historical case learning. | https://golash.in/finalist/ |
| CaseComp HQ | Preparation and development platform | Competition discovery, practice cases, structured feedback, progress tracking, team preparation, coach/institutional features and MPRI model (Mindset, Performance, Reflection, Integration) | Preparation is longitudinal, not only solving one case. Our platform should retain practice history and convert feedback into training plans. | https://casecomphq.com/ |
| Management Consultant B1 (DogInfantry) | Portable consulting skill / knowledge base | Model-agnostic consulting workflow; extensive reference modules; MECE, hypothesis-driven problem solving, market sizing, industry methods, storylining, case-interview coaching and scoring | Closest analogue to the portable-skill layer. Do not duplicate its general consulting library. Differentiate on competition constraints, rubric adaptation, winner evidence, team workflow and empirical validation. | https://github.com/DogInfantry/claude-skill-management-consultant-B1 |
| Replay for Educators | Role-play / competition training | Competition-specific role-play library built from case, buyer materials and rubric; AI coach, student practice plans and instructor progress tracking | Judge/customer interaction and repeated deliberate practice deserve a dedicated training subsystem. It is sales-competition oriented, not a general strategy-case solver. | https://www.replayhq.com/competition-prep |
| Case competition slides skill (Calvinkub) | Narrow portable skill | Consulting-style deck structure, answer-first summary, action titles, charts, financials, appendix and HTML/PPTX output | Deck production is a useful specialist skill, but presentation generation alone is not a complete case-solving method. | https://github.com/Calvinkub/super_subagent_skill_Hackathon/tree/main/skills/case-competition-slides |
| Untap Compete | Competition administration | Competition microsites, submissions, weighted rubrics, reviewer workflows, scoring and audit trail; AI optional | Organiser-side infrastructure is adjacent. Avoid scope creep; integrate only if platform customers need it. | https://untap.tech/products/untap-compete |

## 3. What the public competition rubrics tell us

A Sprott School of Business internal case competition publishes a rubric weighting problem/situation analysis (20%), options (10%), recommendation (15%), implementation/feasibility (25%), presentation (15%) and Q&A/defence (15%). It also says multiple approaches may be defensible and substance matters more than polish alone. This is a useful example, not a universal rubric.

HCGCC's published process changes by stage: initial submissions emphasise issue diagnosis, analysis, innovation and metrics/validation; regional videos emphasise presentation logic, speaking and teamwork; finals add deeper analysis, recommendation and live Q&A. The skill must therefore re-read the rubric for each round rather than use a fixed universal score.

A 2026 Sprott competition's AI policy explicitly permits generative AI only in a specified preparation phase and requires disclosure; earlier analysis is restricted to printed materials and non-electronic tools. This demonstrates why compliance checking must be the first gate and must be competition-specific.

Sources:
- https://sprott.carleton.ca/sprottcompetes/fall-case-competition/
- https://www.casecomp.org/guidelines-rules
- https://www.casecomp.org/manual

## 4. Competitive gap and our defensible position

Do not claim “no one has built this.” Public products already cover much of the workflow. The opportunity is to combine them into a rigorously validated system with a stronger evidence and learning loop.

### Proposed differentiation

1. **Competition intelligence layer:** parse the exact rules, round, rubric, format, constraints and AI-use policy; convert them into a live success map.
2. **Case classification engine:** infer decision archetype, industry, stakeholder context and primary/secondary analytical disciplines; expose confidence and ambiguity.
3. **Adaptive playbooks:** activate only relevant methods and calculations; avoid framework dumping.
4. **Evidence and assumption ledger:** trace every material claim to case data, primary source, calculation or labelled assumption; preserve source date and limitations.
5. **Decision-quality engine:** compare multiple options, financial/operational feasibility, implementation sequencing, risks and contingencies.
6. **Human/stakeholder intelligence:** analyse customer jobs, observed pain, incentives, trust, adoption barriers and sentiment without pretending to read emotions.
7. **Independent red-team:** separate reviewer challenges assumptions, feasibility, financial model, ethics, competitor response and judge objections.
8. **Competition memory and winner corpus:** store public cases, rubrics, winner interviews, publicly released decks and post-event feedback with provenance and rights-aware handling.
9. **Deliberate-practice coach:** timed simulations, Q&A drills, team role practice, feedback and progress tracking.
10. **Benchmark harness:** test on historical cases with known rubrics and outcomes; compare against baseline LLM, generic consultant skill and available competitor workflows.

### What is not yet proven

- That any current competitor lacks a winner-pattern database or niche classification internally.
- That our combined architecture produces better competition outcomes.
- That public winner stories reveal causal reasons for winning; they are often self-reported and affected by survivorship bias.
- That a rubric score predicts actual ranking; many panels use comparative judgement and deliberation.

Treat these as validation questions, not marketing claims.

## 5. Product architecture: skill + platform

### Layer A — Portable skill

- `SKILL.md`: concise operating contract and workflow.
- `references/`: domain playbooks, competition formats, methods, evidence rules and examples.
- `templates/`: intake, evidence ledger, issue tree, option matrix, financial model assumptions, implementation plan, storyboard and judge scorecard.
- Platform adapters: instructions for supported skill formats and plain-file fallback.

The skill must remain useful without the platform. It should not depend on private APIs or hidden state.

### Layer B — Platform

1. **Workspace and case intake:** upload prompt, exhibits, rules, rubric and deliverable constraints.
2. **Document intelligence:** OCR/table extraction, source references, contradiction detection and case-fact extraction.
3. **Case graph:** decisions, objectives, constraints, stakeholders, hypotheses, evidence, metrics and dependencies.
4. **Orchestrator:** selects workflow and niche playbooks; delegates bounded tasks to specialist agents when available.
5. **Research workspace:** query plan, source capture, evidence ledger, freshness and reliability labels.
6. **Analysis workspace:** issue trees, calculations, scenario models and option comparisons.
7. **Review bench:** independent finance, operations, customer, ethics, competitor and judge reviewers.
8. **Deliverables:** outline, memo, slide storyboard, deck export, appendices and Q&A bank.
9. **Practice studio:** timed rounds, judge simulation, presentation rehearsal and team role allocation.
10. **Learning and benchmarking:** performance history, failure taxonomy, versioned prompts/playbooks and offline evaluation results.

## 6. Recommended development roadmap

### Stage 0 — Benchmark before building (now)
- Run structured feature walkthroughs of CaseEdge, Finalist and CaseComp HQ.
- Review Management Consultant B1 repository structure and licence before reusing anything.
- Build a feature matrix with “observed / tested / not verified” labels.
- Collect 20–30 public cases with original prompts, rubrics and official outcomes where available.

### Stage 1 — Portable skill v1
- Consolidate universal workflow and niche router.
- Add explicit competition compliance gate and rubric parser.
- Add evidence ledger and claim verification checklist.
- Add option comparison, financial feasibility and implementation gates.
- Add red-team and judge simulation protocols.

### Stage 2 — Evaluation harness
- Select 10 diverse historical cases (marketing, finance, operations, sustainability, technology, social impact, growth, crisis, healthcare and entrepreneurship).
- Build gold-standard evaluation packets: case, rubric, public winning outcome if available, and expert-reviewed scoring guide.
- Blind-score outputs on diagnosis, evidence, differentiation, feasibility, economics, implementation, narrative and defence.
- Compare base model, skill v1, and skill v1 plus niche playbooks.
- Track factual errors, unsupported claims, missed constraints and time/cost.

### Stage 3 — MVP platform
- Upload and parse case/rules/rubric.
- Generate case classification and success map.
- Research plan and evidence ledger.
- Structured analysis and solution comparison.
- Red-team review and Q&A simulation.
- Export a presentation storyboard and appendix plan.

### Stage 4 — Differentiation
- Public winner intelligence database with source provenance.
- Niche-specific evidence libraries and reusable calculations.
- Team collaboration and role-based work allocation.
- Timed practice and progress tracking.
- Adaptive feedback from prior practice.

### Stage 5 — Validation and commercialisation
- Pilot with student teams and faculty/coaches.
- Measure rubric-aligned blind-review improvement, not just user satisfaction.
- Track submission compliance, time saved, factual error rate, revision count and Q&A performance.
- Only make performance claims supported by controlled or clearly described pilot evidence.

## 7. Initial benchmark test design

For each historical case, compare three conditions:

A. Base LLM with a simple “solve this case” prompt.  
B. Base LLM plus portable skill.  
C. Base LLM plus skill, evidence tools and specialist review workflow.

Use identical input documents and tool access. Have reviewers blind to the condition score outputs. Score each dimension against the actual rubric where possible; otherwise use a pre-registered common scorecard. Keep outcome data (actual winner) separate from solution quality scores because winning teams may have advantages not observable in public materials.

**Primary success metric:** improvement in blind expert scoring against the competition's real rubric.  
**Secondary metrics:** evidence traceability, feasibility, numerical correctness, missed constraints, distinctiveness, revision efficiency and Q&A robustness.

## 8. Sources reviewed

- CaseEdge product description: https://caseedge.in/
- Finalist by golash: https://golash.in/finalist/
- CaseComp HQ: https://casecomphq.com/
- Management Consultant B1 GitHub: https://github.com/DogInfantry/claude-skill-management-consultant-B1
- Replay competition preparation: https://www.replayhq.com/competition-prep
- Case competition slides skill: https://github.com/Calvinkub/super_subagent_skill_Hackathon/tree/main/skills/case-competition-slides
- Untap Compete: https://untap.tech/products/untap-compete
- Sprott case competition: https://sprott.carleton.ca/sprottcompetes/fall-case-competition/
- HCGCC manual: https://www.casecomp.org/manual
- HCGCC judging guidelines: https://www.casecomp.org/guidelines-rules

## 9. Deep teardown update

A deeper public-surface teardown, evidence labels, feature matrix, competitor-by-competitor analysis, product requirements, anti-patterns and validation plan are maintained in [`deep-competitor-teardown.md`](deep-competitor-teardown.md). Key corrections: CaseEdge at `caseedge.in` is distinct from the similarly named case-interview product at `case-edge.com`; Management Consultant B1 currently documents a substantial modular knowledge base and regression suite, but its public EVALS.md also contains source-concealment tests that we explicitly reject.

## 9. Benchmark conclusion

The space is already active. CaseEdge and Finalist are close to the case-solving coach concept; CaseComp HQ addresses competition preparation and progress; Management Consultant B1 is a strong portable consulting knowledge skill; Replay handles repeated role-play coaching. Our product should not claim novelty based on combining generic frameworks or AI agents.

The strongest product thesis is: **a competition-aware decision system that learns from traceable public winner evidence, adapts to each case and rubric, validates practical execution, and trains teams through measurable practice.** This thesis remains a hypothesis until the benchmark and pilot stages demonstrate an advantage.
