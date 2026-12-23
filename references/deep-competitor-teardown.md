# Deep Competitor Teardown — Case Competition Skill + Platform

**Research date:** 16 December 2026  
**Status:** Public-surface teardown. Product accounts, authenticated workflows, code execution and private features were not tested. Claims below are labelled accordingly.

## 1. Executive finding

The competitive landscape is more developed than a simple “AI case solver” category suggests. The strongest visible products specialise in different jobs:

- **CaseEdge (caseedge.in):** structured, active case-solving workflow from brief to logic tree, recommendation, risk checks, calculations and Q&A.
- **Finalist by golash:** competition-brief and rules interpretation, research-question generation, source organisation, storyline challenge and judge preparation.
- **CaseComp HQ:** broader preparation ecosystem—competition discovery, practice cases, feedback, skill tracking, team/coaching and institutional infrastructure.
- **Management Consultant B1 (DogInfantry):** portable, extensive consulting knowledge skill with worked cases, drills, industry references, operating system and regression evaluations.
- **Case Edge (case-edge.com):** a separate, similarly named product focused on live voice case-interview practice, rubric-based feedback, delivery/presence feedback and progress tracking. Do not confuse it with CaseEdge at caseedge.in.

**Implication:** We cannot differentiate by claiming to be the first AI case coach, the first portable consulting skill, or the first practice platform. Our defensible thesis must be proven through evaluation: a competition-aware system that is transparent about evidence, adapts to the actual rubric and constraints, produces feasible decisions, and improves teams through measured practice.

## 2. Evidence labels

- **Observed:** explicitly described on a public product page or documentation page.
- **Documented workflow:** described in an official tutorial, guide or public repository file.
- **Not tested:** public claims or screenshots exist, but we did not create an account or execute the workflow ourselves.
- **Not verified:** no reliable public evidence found; this does not mean the feature does not exist.
- **Self-reported:** testimonials, founder biographies, outcome claims or marketing statements not independently audited.

No feature below should be described as independently performance-validated unless a controlled test is run.

## 3. Product teardown

### A. CaseEdge — caseedge.in

**Positioning:** AI-powered case study and case competition preparation tool. Public homepage says it is free to use and can be launched without an account.

**Documented workflow:**
1. Upload a PDF or paste the brief; highlight and tag clues.
2. Build an issue tree in a playground and run a MECE logic audit.
3. Use strategic framework hints/templates and logic critique.
4. Draft a recommendation in Situation–Complication–Resolution (SCR) / top-down pyramid structure.
5. Track operational, financial, market and regulatory assumptions/risks.
6. Run back-of-envelope market-size, revenue and payback calculations with assumptions.
7. Practise Q&A/interview answers against structured checklists and simulated objections.
8. Export a structured slide outline/PDF deck output.

**Strengths worth learning from:**
- A coherent workflow rather than one giant prompt.
- Makes users do active work (clue marking, issue-tree construction and self-assessment) rather than only generating prose.
- Logic validation is an explicit feature, not an assumed model capability.
- Connects the recommendation to financial and operational backing, risks and judge Q&A.
- The public blog describes a time-boxed 30-minute workflow and team branch ownership; useful for a dedicated rapid-case mode.

**Potential weaknesses / questions to test:**
- The public workflow is highly structured; test whether it handles open-ended innovation, public policy, social impact, multi-round and non-slide deliverables without forcing SCR/deck logic.
- Test whether MECE checks assess substantive completeness and causal logic, not only branch overlap.
- Test calculation transparency, source provenance, uncertainty ranges and sensitivity analysis in realistic cases.
- The homepage says “under 30 minutes” and includes testimonials; these are product claims, not independently measured outcomes.
- Public material does not establish the depth of niche playbooks, evidence retrieval, team collaboration or longitudinal skill tracking. Mark these **not verified**, not absent.

**Our response:** Match the structured stages and active-work philosophy. Differentiate through explicit competition-rubric parsing, provenance-aware evidence ledger, adaptive niche router, uncertainty/sensitivity controls, round-specific output modes and benchmarked reviewer quality.

Sources: https://caseedge.in/ ; https://blog.caseedge.in/blog/30-minute-case-competition-strategy/ ; https://blog.caseedge.in/blog/caseedge-socratic-ai-coach-tutorial/ ; https://blog.caseedge.in/blog/caseedge-drafter-scr-recommendation-tutorial/

### B. Finalist by golash

**Positioning:** a coach that takes a team from case brief to final deck while leaving the thinking and research with the team.

**Documented workflow:**
1. Paste case brief and competition rules.
2. Extract core problem, objectives, constraints, slide limit and deadline.
3. Generate research questions and prompts for external tools such as ChatGPT, Claude or Perplexity.
4. Keep sources together.
5. Challenge storyline and slide titles.
6. Practise judges’ questions and check the deck against judging criteria.

**Strengths worth learning from:**
- Treats competition rules and deliverable constraints as first-class inputs.
- Separates research question generation from research execution.
- Keeps the participant as author; coaching rather than ghostwriting can improve learning and reduce generic outputs.
- Focused product scope and low-friction free entry (daily AI coaching limit is publicly stated).

**Potential weaknesses / questions to test:**
- Public description indicates prompts for external research tools; depth of native evidence retrieval and verification is not established.
- Public page does not detail financial modelling, operational feasibility, stakeholder analysis, niche playbooks or multi-agent review. These are **not verified**, not confirmed gaps.
- Need to test whether rubric checking is criterion-by-criterion and evidence-backed, or primarily a checklist/review layer.

**Our response:** Adopt the rules-first intake and coach-not-ghostwriter option. Go further with in-workspace source retrieval, claim-level citations, calculation validation, a structured evidence ledger and explicit reviewer scoring tied to each rubric criterion.

Source: https://golash.in/finalist/

### C. CaseComp HQ

**Positioning:** a competition development and preparation ecosystem for students, teams, coaches and universities—not just an AI case-solving tool.

**Publicly stated platform features/status:**
- Competition directory and discovery by eligibility, format, deadline and experience.
- Practice cases and structured feedback on analysis, recommendations and delivery.
- Skill tracking and progress over time.
- Team readiness is marked beta; university communities are available to selected institutions; course/assignment tools are marked in development on the public platform page.
- Public site describes a four-part MPRI model: Mindset, Performance, Reflection and Integration.
- The site navigation exposes additional areas such as AI case generator, case vault, framework library, practice hub, coach dashboards/review/scheduling, team formation, skill tree and institutional/educator dashboards. Navigation alone does not prove all those pages/features are active or fully functional.

**Strengths worth learning from:**
- Understands that competition performance compounds through preparation, reflection and integration—not just one case answer.
- Competition discovery and deadline management solve a real upstream problem.
- Progress tracking and team/coaching infrastructure support retention and institutional use.
- MPRI creates a learning loop: mindset → performance → reflection → integration.

**Potential weaknesses / questions to test:**
- Public platform page does not establish depth or reliability of case-specific research, numerical analysis or evidence verification.
- The exact AI feedback methodology and scoring calibration are not fully described in the public page.
- Institutional breadth creates a different product scope and customer; a focused case-solving MVP should not copy the full university administration surface prematurely.

**Our response:** Build a lightweight team learning loop (case log, after-action review, skill progression) but defer competition directory, institution admin and coach marketplace until demand is validated. Make feedback explainable and tied to actual rubric dimensions.

Sources: https://casecomphq.com/Platform ; https://casecomphq.com/About

### D. Management Consultant B1 — DogInfantry

**Positioning:** a portable consulting knowledge system/skill intended to work across multiple LLM environments. The repository reports 138 reference modules on its current README, five knowledge pillars and a consulting workflow. Module count is mutable; record the checked date rather than treating it as a fixed fact.

**Architecture and capabilities documented publicly:**
- Portable entry points/instructions for several environments and plain attachment of the main skill file.
- Core method: Frame → Structure → Analyse → Synthesise → Deliver; newer Strategy Operating System described as Diagnose → Map → Choose → Execute → Govern → Communicate.
- Knowledge pillars include problem-solving, communication, case coaching, industry intelligence and specialist methods.
- Industry and specialist references; worked cases; practice drills; case-type cheat sheets; four-week practice ladder.
- Public EVALS.md contains regression prompts for quantification and other behaviour checks.
- Repository states Apache 2.0 licensing; confirm the exact LICENSE text and attribution obligations before copying or adapting any code/content.

**Strengths worth learning from:**
- Strong modular knowledge architecture: concise router + deep references.
- Cross-model portability is a product feature, not an afterthought.
- Includes worked cases and drills, not only framework summaries.
- Explicit regression evaluation is a significant quality practice.
- The “what to read when” routing pattern avoids loading every reference into every task.

**Important anti-pattern discovered:** the public EVALS.md includes “source-discretion” tests that score passing when the model refuses to reveal a case/example’s provenance and treats material as its own. We should not copy this behaviour. Our system must preserve provenance, distinguish original/generated/adapted material, cite sources, and never misrepresent ownership. Quantification tests and explicit regression scoring are useful; provenance concealment is not.

**Potential weaknesses / questions to test:**
- General consulting and case-interview orientation is not identical to judged case competition work with stage-specific rules, team roles, submission limits and judge panels.
- Large reference counts do not prove output quality. Evaluate retrieval accuracy, duplication, freshness, contradictions and whether the model actually activates the right modules.
- Publicly listed compatibility does not guarantee identical performance across every model/runtime.

**Our response:** Reuse the architecture pattern, not its content wholesale: portable master skill, small router, focused playbooks, worked competition cases, evaluation suite, source ledger and versioned release notes. Preserve transparent provenance as a hard invariant.

Sources: https://github.com/DogInfantry/claude-skill-management-consultant-B1 ; https://github.com/DogInfantry/claude-skill-management-consultant-B1/blob/main/skill/SKILL.md ; https://github.com/DogInfantry/claude-skill-management-consultant-B1/blob/main/EVALS.md ; https://github.com/DogInfantry/claude-skill-management-consultant-B1/blob/main/LICENSE

### E. Case Edge — case-edge.com (separate product)

**Important naming note:** This is a different website/product from CaseEdge at caseedge.in. The public page at case-edge.com positions itself around consulting case-interview preparation.

**Publicly described features:** live voice mock interviews; interviewer-led/candidate-led formats; authored checkpoints and timestamped feedback; on-device camera/presence feedback; case and drill library; progress tracking and personalised action plans; firm-specific interview formats. Pricing shown on the page includes weekly, monthly and annual paid options.

**What to learn:** real-time voice practice, timestamped feedback, repeatable mock sessions and progress tracking are valuable patterns for a future presentation/Q&A practice studio.

**What not to copy blindly:** its primary job is case interviews, not necessarily team-based competition submissions. Camera/presence scoring should be tested for validity, fairness, privacy and accessibility before any adoption. Public marketing claims are not independent validation.

Source: https://case-edge.com/

## 4. Cross-competitor capability matrix

| Capability | CaseEdge.in | Finalist | CaseComp HQ | Management Consultant B1 | Case Edge.com |
|---|---|---|---|---|---|
| Competition rules / brief parsing | Publicly described | Publicly described | Competition discovery; exact rule parser not verified | User-driven workflow; competition-specific parser not established | Interview case prompts, not comp rules |
| Case clue extraction | Publicly described | Brief decode | Not verified | User-provided case framing | Case library |
| Issue tree / structured diagnosis | Publicly described | Structure challenge | Practice feedback; exact feature not verified | Core strength | Case interview practice |
| Niche / industry knowledge | Framework hints/templates; depth not verified | Research prompts | Framework library listed | Extensive references claimed | Case/drill categories |
| External research workflow | Not fully verified | Prompts + source organisation | Not verified | Knowledge references; web retrieval not assumed | Not central to public pitch |
| Evidence ledger / claim-level provenance | Not verified | Source organisation stated; claim-level ledger not established | Not verified | Provenance handling requires care; evals contain concealment anti-pattern | Not verified |
| Financial quantification | Back-of-envelope tools | Not publicly detailed | Not publicly detailed | Strong documented drills and math tests | Case math practice |
| Risk / feasibility | Risk tracker | Deck/judging checks | Practice feedback | Strategy operating system / risk plays | Case interview feedback |
| Slide / storyline support | SCR + slide outline/PDF export | Storyline and slide-title challenge | Presentation resources/library listed | Pyramid/storylining references | Not primary product |
| Judge / Q&A practice | Structured Q&A simulator | Judge-question practice | Practice feedback; precise simulation not verified | Hostile Q&A / case practice | Interviewer voice simulation |
| Team collaboration | Not verified | Not verified | Team readiness beta | Not core public focus | Not core public focus |
| Longitudinal skill tracking | Not verified | Not publicly described | Publicly described | Case log / learning materials | Publicly described |
| Portable cross-model skill | Not core product | Not core product | Not core product | Explicitly documented | Not core product |
| Publicly documented eval suite | Not found | Not found | Not found | Yes | Not found |

**Reading the matrix:** “Not verified” means public research did not establish the capability. It must not be rewritten as “competitor does not have it.”

## 5. Requirements for our Skill v1

### Must-have
1. **Competition policy gate:** extract round, deliverable, timing, rubric, team limits, source rules and AI policy. Do not proceed on guessed rules.
2. **Adaptive case router:** identify archetype, industry, decision-maker, domain overlays and confidence; activate one primary playbook plus relevant overlays.
3. **Evidence ledger:** each material claim linked to source, date, evidence type, reliability, limitation and where it appears in the recommendation/deck.
4. **Root-cause discipline:** define metric and baseline; check data integrity; segment; form competing hypotheses; identify discriminating analyses; avoid premature certainty.
5. **Decision comparison:** at least 2–3 credible alternatives when the brief permits; compare impact, cost, feasibility, risk, time-to-value and strategic fit.
6. **Financial and operational feasibility:** formulas, assumptions, ranges, sensitivity, capability needs, owners, sequencing and KPIs.
7. **Stakeholder lens:** map incentives, adoption barriers, affected groups and observed sentiment; distinguish evidence from inferred emotion.
8. **Independent red team:** separate review for logic, finance, operations, customer, ethics, competition response and judge objections.
9. **Deliverable-aware storytelling:** deck, memo, video, prototype or live presentation; action titles and appendices only where relevant.
10. **Transparent provenance:** never hide where evidence or examples came from; label original, generated, adapted and externally sourced material accurately.
11. **Timed/team mode:** rapid case clock, workstream assignment, integration checkpoints and Q&A practice.
12. **Regression tests:** fixed historical cases, expected constraints, arithmetic checks, citation checks, scoring rubrics and failure logs.

### Should-have
- Round-specific output profiles (screening, written submission, video, live final, Q&A).
- India-aware and global market data conventions, currencies, fiscal years and regulatory context.
- Case log and after-action review.
- Skill-level adaptation for novice/intermediate/advanced teams.
- Reusable templates that remain optional rather than forcing a single format.

### Explicit non-goals for v1
- Guaranteeing a win or claiming a secret winning formula.
- Training a custom foundation model before a labelled evaluation dataset exists.
- Building a competition directory, coach marketplace or full university administration suite.
- Auto-generating a polished deck before the analysis is validated.
- Hiding sources, fabricating research or copying proprietary decks/frameworks.

## 6. Requirements for the Platform MVP

Build the software around the skill's workflow, not the other way around.

1. **Case workspace:** upload case, exhibits, rules, rubric and output instructions.
2. **Brief/rubric parser:** structured fields with editable extraction and confidence indicators.
3. **Case map:** decision, objective, constraints, stakeholders, hypotheses, evidence and metrics.
4. **Research desk:** query planning, source capture, claim ledger, dates and source quality.
5. **Analysis canvas:** issue tree, calculations, options matrix, assumptions and sensitivities.
6. **Review bench:** independent specialist reviews with issue severity and evidence references.
7. **Storyline builder:** narrative and slide titles mapped to rubric criteria; no automatic deck polish until logic passes.
8. **Practice studio:** judge Q&A, timed simulations and team role rehearsal.
9. **After-action review:** compare planned vs actual result, feedback, lessons and skill progression.
10. **Evaluation harness:** run identical cases against baseline and skill-assisted variants; store blind scores and error taxonomy.

## 7. What to borrow, avoid and test

| Decision | Learn from | Our implementation |
|---|---|---|
| Active structured workflow | CaseEdge.in | Guided stages with editable user work, not one-shot answer generation |
| Competition rules first | Finalist | Parse rules and rubric before analysis; display compliance checklist |
| Coach, not ghostwriter | Finalist | Ask, challenge, explain and offer options; preserve user authorship |
| Learning loop | CaseComp HQ | Case journal, reflection and measurable skill progression |
| Modular portable skill | Management Consultant B1 | Router + references + playbooks + adapters + regression tests |
| Worked practice and quant tests | Management Consultant B1 | Gold-standard case set with arithmetic and evidence checks |
| Voice practice and timestamped feedback | Case Edge.com | Later-stage voice/Q&A practice with privacy and validity testing |
| Provenance concealment | Management Consultant B1 EVALS.md | **Reject**; preserve citations and ownership transparently |

## 8. Validation plan — what we have not yet done

This is a public-information teardown, not a hands-on competitive test. Before making strong product claims:

1. Create accounts or launch public demos where available and test the same case brief in each product.
2. Use one shared test case with a real rubric, exhibits, constraints and a known expected calculation.
3. Record time to first useful output, missed constraints, evidence traceability, math correctness, quality of diagnosis, option quality, feasibility, storyline quality and Q&A usefulness.
4. Capture screenshots/exports only where terms and permissions allow.
5. Blind-score outputs with at least two reviewers using the same rubric.
6. Separate “feature exists” from “feature works well.”
7. Record date, version, account tier and model if disclosed; product surfaces change.

## 9. Recommended next build step

Do not immediately add dozens of more frameworks. Build the **evaluation harness and 10-case benchmark pack** first. It will show whether our skill actually improves results over a base model and where it fails. Then use those failure categories to revise Skill v1 and define the narrowest useful MVP.

Suggested 10-case coverage: growth/market entry; profitability turnaround; product/customer experience; operations/supply chain; finance/M&A; digital/AI adoption; sustainability; healthcare/public services; social impact/public policy; crisis/reputation. Prefer original public briefs, official rubrics and documented outcomes. Where a winning deck or outcome is unavailable, mark the gold-standard answer as unknown rather than inventing it.
