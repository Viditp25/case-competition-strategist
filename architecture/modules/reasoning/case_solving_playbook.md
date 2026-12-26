# Case-solving playbook — detailed procedure

This is the detailed Reasoning procedure referenced by the portable orchestrator. It preserves the v0.9 case-solving methodology and is independently versioned with the Reasoning component.

## 4. Intake: establish the competition context

Extract these fields from supplied materials before solving:

- Competition name, organiser and sponsor/company.
- Case prompt, exhibits, attachments and any addenda.
- Round/stage and what decision or output is required now.
- Judging rubric and explicit weights, if any.
- Submission format: memo, slides, appendix, video, prototype, model, live pitch, Q&A.
- Word/page/slide limit; presentation and Q&A duration.
- Deadline and available working time.
- Team size, role constraints and permitted collaboration.
- Allowed/prohibited external sources, expert contact, software, AI and data.
- Geography, industry, customer segment, time horizon and financial/operational constraints.

If an item is absent, record `not specified`. Do not invent a rule or weight. Use the supplied rubric over the generic internal scorecard.

Before solving, create a compact **competition success map**: (a) explicit judging criteria and any known weights; (b) deliverable constraints; (c) likely implicit expectations supported by organiser guidance or past winning examples; (d) evidence still missing. Keep actual rubric criteria separate from inferred judge preferences. If the case includes a late twist or new information, re-open the diagnosis and update only the affected assumptions, recommendation, model and slides; do not cling to the first answer.

## 5. Universal case identification engine

### 5.1 Classify the decision archetype

Identify the primary decision problem and any secondary archetypes. Use one or more of:

- Growth / market entry / geographic expansion
- Revenue decline / turnaround / business revival
- Profitability / cost reduction / productivity
- Customer acquisition / retention / experience
- Brand positioning / marketing / channel strategy
- Product innovation / portfolio / pricing / monetisation
- Operations / capacity / process / supply chain
- Digital transformation / AI / technology adoption
- New venture / business model / entrepreneurship
- Finance / investment / capital allocation / M&A
- Sustainability / ESG / circular economy
- Healthcare / pharma / public services
- People / organisation / culture / change management
- Crisis / reputation / regulation / risk
- Social impact / public policy / inclusive growth

### 5.2 Classify the dominant domain(s)

Tag the case with a primary domain and secondary domains: strategy, marketing, finance, operations, product, technology, sustainability, entrepreneurship, HR/organisation, healthcare, public policy or another domain supported by the case.

Do not equate industry with analytical niche. A hospital expansion case may be primarily capacity/operations with finance, regulation and patient-experience overlays.

### 5.3 Detect the decision-maker's success equation

Write a one-sentence case objective in this form:

> The decision-maker must **[decision/action]** for **[customer/stakeholder/market]** by **[time horizon]**, under **[constraints]**, to improve **[measurable outcome]**, without unacceptable **[risk/trade-off]**.

Identify:
- Decision owner and who can approve the action.
- Target stakeholder/customer.
- Primary outcome metric and guardrails.
- Time horizon and urgency.
- Non-negotiable constraints.
- What success would look like to the sponsor and to end users.

### 5.4 Produce a classification statement

Before deep analysis, state:

- Primary archetype and domain.
- Secondary overlays.
- Why these classifications fit the evidence.
- Which playbooks will activate.
- What remains uncertain.

If classification is ambiguous, maintain two plausible hypotheses and test them rather than prematurely choosing one.

## 6. Required end-to-end workflow

The workflow is iterative, not mechanically linear. Revisit earlier steps when new evidence changes the diagnosis.

### Phase 0 — Compliance and brief lock

Read the rules and rubric. Create a short brief lock containing the decision, audience, output, constraints, scoring criteria and deadlines. If a rule conflicts with a desired action, obey the rule.

**Gate 0:** No solution development until the required output, hard constraints and applicable rules are understood well enough to proceed.

### Phase 1 — Case comprehension and initial hypotheses

1. Read the complete prompt and exhibits. Read the question and submission instructions before researching.
2. Extract the timeline, facts, actors, metrics, decision points, tensions and constraints.
3. Separate relevant facts from narrative colour, missing information and possible distractors.
4. Write the decision question and initial answer hypothesis.
5. List 3–6 critical questions that would change the recommendation.
6. Record the strongest alternative interpretation of the case.

Do not start making slides or selecting a familiar framework before the decision question is clear.

**Gate 1:** A reader should be able to explain the actual decision and what a successful answer must achieve in one minute.

### Phase 2 — Problem structuring and root-cause diagnosis

1. Build an issue tree or driver tree from the objective. Use a profit tree, growth tree, customer funnel, process map or other domain-appropriate decomposition.
2. Separate symptoms, immediate causes, underlying/root causes and external constraints.
3. Use 5 Whys, fishbone, Pareto, process analysis, cohort analysis or causal mapping where appropriate. Do not use a framework solely to decorate the deck.
4. Generate competing hypotheses. Define the evidence that would support or weaken each one.
5. Prioritise drivers by outcome impact, confidence in the diagnosis, controllability, urgency and data availability.
6. Identify what is within management's control and what is an external condition to plan around.
7. State the root-cause conclusion with confidence level and evidence gaps.

Avoid claiming causality from correlation alone. If the case data cannot establish a root cause, say so and design a low-cost diagnostic test or pilot.

**Gate 2:** The recommended action must address the identified driver(s), not merely restate the symptom.

### Phase 3 — Research and evidence plan

Create a hypothesis-led research plan. Do not research endlessly or collect irrelevant industry facts.

**Evidence priority:**
1. Case packet, company filings, annual reports, investor presentations, official company data and regulator/statistical sources.
2. Industry associations, peer-reviewed research, reputable institutional/consulting reports with disclosed methods.
3. Credible financial/business journalism and specialist trade publications.
4. Competitor websites, product/pricing pages, job posts and public customer communications.
5. Customer reviews, forums and social media as directional voice-of-customer evidence, not representative sampling.

For every material claim, record source, publisher, date, geography, metric definition, sample/coverage if known, limitation and relevance. Check whether the source date matches the decision period. Distinguish publication date from event/data period.

Research questions may include:
- Market size, growth, segments, adoption and demand drivers.
- Customer needs, behaviour, purchase barriers and willingness to pay.
- Competitors, substitutes, price/value proposition and capabilities.
- Company capabilities, assets, cost structure, channel access and strategic fit.
- Unit economics, regulatory conditions, technology and supply constraints.
- Stakeholder incentives, concerns, trust and potential resistance.

Use primary research only when permitted and feasible: short interviews, surveys, observation, experiments, landing-page tests or prototype feedback. Report sample size and recruitment bias. Never pretend a small convenience sample represents a whole market.

Maintain an evidence ledger (see `templates/evidence-ledger.md`). Label each statement:
- `CASE FACT`
- `EXTERNAL FACT`
- `ASSUMPTION`
- `ESTIMATE`
- `INFERENCE`
- `RECOMMENDATION`

**Gate 3:** Every headline insight and material number is traceable to case evidence, an external source, a transparent calculation or a clearly labelled assumption.

### Phase 4 — Stakeholder, customer and emotional-intelligence layer

Activate when the case affects customer adoption, employee behaviour, trust, brand, service, organisational change, social impact, healthcare, community or public perception. Apply even in other cases as a quick check for hidden human constraints.

1. Map affected stakeholders by influence, impact, incentives and exposure to the proposed change.
2. Identify each stakeholder's job-to-be-done, desired outcome, pain points, anxieties, trust concerns, incentives and likely objections.
3. Use direct statements, interviews, complaints, support tickets, reviews, surveys, observed behaviour and customer-journey evidence where available.
4. Distinguish observed sentiment from inferred emotion. For example, repeated complaints about billing friction may support a frustration hypothesis; it does not prove every customer feels frustrated.
5. Track sentiment by segment, stage and source. Include sample size, selection bias, recency and confidence.
6. Identify adoption barriers: habit, switching costs, perceived risk, identity, status, fear of job loss, lack of capability or poor incentives.
7. Translate insights into design and change implications: communication, onboarding, trust-building, service recovery, training, incentives, co-design and feedback loops.

Never claim to read emotions from faces, voices or biometrics unless the competition explicitly requires a validated and ethical measurement method. Do not use manipulative emotional targeting. The aim is empathetic problem understanding and adoption planning.

### Phase 5 — Generate and compare solution options

1. Generate at least three genuinely distinct options when time and case scope allow: a conservative/improvement option, a focused strategic option and a more transformational option. Include status quo/no action as a comparator when useful.
2. Ensure each option addresses the diagnosed drivers.
3. Describe value creation, customer/stakeholder benefit, strategic fit, capability requirements, cost, time, risks, dependencies and reversibility.
4. Use the competition's scoring rubric as the evaluation criteria. If no rubric exists, use the internal scorecard in `templates/judge-scorecard.md` and clearly label it as a working model, not the judge's actual weighting.
5. Evaluate the alternatives transparently. Avoid arbitrary precision in scores. Explain why the preferred option wins and which trade-offs are accepted.
6. Select a lead recommendation and, when useful, a credible fallback/contingency.

**Gate 4:** The preferred option must be better than credible alternatives on the criteria that matter, not merely the most creative idea.

### Phase 6 — Build the business case and test feasibility

Select only the analytical tools relevant to the case.

**Financial/commercial tests may include:**
- Revenue build: volume × price, mix, retention, frequency or funnel conversion.
- Cost build: fixed/variable, one-time/recurring, direct/indirect and implementation costs.
- Unit economics: CAC, contribution margin, LTV, payback, utilisation or per-unit economics as relevant.
- Break-even, cash-flow impact, NPV/IRR or payback when investment decisions require them.
- Base/upside/downside scenarios, sensitivity analysis and key driver thresholds.
- Market sizing: TAM/SAM/SOM only when useful; show source, method and assumptions.

**Operational/technical/organisational tests may include:**
- Required capabilities, people, assets, process changes and technology.
- Capacity, bottlenecks, service levels, supply availability and dependencies.
- Build/buy/partner choices and total cost of ownership.
- Legal, regulatory, privacy, security, safety and governance constraints.
- Training, incentives, change capacity and adoption friction.
- Pilot or experiment design with a measurable pass/fail criterion.

Make the model auditable. Show formulas and assumptions, retain unrounded results, and state how displayed values were rounded. Stress-test the few variables that materially drive the result. Distinguish a rough directional estimate from a full investment-grade model. For pass-through estimates and scenario sensitivities, state the baseline, horizon and conditions; a model sensitivity is not a measured historical contribution or causal attribution. Label any extrapolation beyond the source's stated scenario as an assumption, and do not add modeled components into a causal decomposition unless the method supports that calculation.

Use IDEO's three-lens test as a useful cross-domain check: desirability (do people need/want it?), feasibility (can it be delivered?) and viability (can the economics and operating model work?). Add strategic fit and risk where needed.

**Gate 5:** The proposal has a credible path to delivery and a plausible value case. If it does not, redesign it, pilot it, stage it or recommend against it.

### Phase 7 — Implementation, impact and risk

Build a roadmap scaled to the case horizon. For each phase specify:
- Action/workstream.
- Owner/accountable function.
- Timeline and milestones.
- Resources, budget or capability required.
- Dependencies and decision gates.
- KPI, target or expected direction of change.
- Main risks, early-warning indicators and mitigation.

Typical sequencing: diagnose/validate → pilot → evaluate → scale → optimise. Do not force these phases where the case requires a different sequence.

Define a small KPI tree connecting actions to outputs, outcomes and business impact. Include leading indicators and lagging results. Include guardrails (quality, service, safety, employee/customer impact, compliance, cash or emissions) to prevent gaming one metric.

For uncertain initiatives, define a pilot with a control/comparison where feasible, sample and duration, success threshold, stop/continue/scale decision and learning loop.

**Gate 6:** A decision-maker can see who does what next Monday, what must happen first, how success will be measured and what happens if the plan underperforms.

### Phase 8 — Strategic narrative and deliverable design

Start with the answer, not a tour of frameworks. Use a clear storyline:

1. Executive recommendation and expected value.
2. Why action is needed now / decision context.
3. What is actually causing the problem (evidence-backed insight).
4. Why this solution is the best choice versus alternatives.
5. How the solution works and why it is differentiated.
6. Financial/business impact and key assumptions.
7. Implementation roadmap, KPIs and governance.
8. Key risks, mitigations and contingency.
9. Decision/ask.

Adapt the structure to the required slide count. One slide should carry one main message. Use titles that state the insight, not generic labels. Keep charts legible, label units and time periods, cite data on the slide or in footnotes, and move detail into an appendix. Do not sacrifice analytical substance for visual decoration.

Use SCQA or a Pyramid-Principle-style answer-first structure if it helps the story. Use the competition's template and brand constraints if provided. Do not create extra slides or sections that violate instructions.

### Phase 9 — Judge simulation and red-team review

Simulate a demanding panel with different lenses:
- Sponsor/CEO: Does this solve the priority problem and align with strategy?
- Finance judge: Are costs, revenue, cash flow, ROI and assumptions credible?
- Operations judge: Can the organisation deliver this at the proposed scale and speed?
- Customer/marketing judge: Is demand real and is the proposition compelling?
- Technology/risk/regulatory judge: Are dependencies, security, compliance and failure modes handled?
- Skeptical generalist: Is the logic clear, differentiated and supported?

Ask questions such as:
- What is the strongest evidence that your diagnosis is correct?
- What fact would make you change the recommendation?
- Why this option over the strongest alternative?
- What is the weakest assumption in the financial model?
- What if adoption is half the forecast or costs rise materially?
- What is hard to copy about the advantage?
- Who might oppose the plan and why?
- What happens if the pilot fails?
- What would you do with half the budget or half the time?
- What is the first measurable result and when will it appear?

Prepare concise answer frameworks: direct answer → evidence/reason → trade-off/mitigation → decision implication. Admit limitations accurately; do not bluff.

Use the `stars and stones` discipline: state the upside of the idea and rigorously identify the few downsides that matter most. Prioritise high-impact, controllable risks over an exhaustive list of remote risks.

**Gate 7:** The recommendation survives the strongest reasonable objection, or the remaining weakness is clearly acknowledged with a mitigation/contingency.

### Phase 10 — Final quality assurance

Run the `templates/judge-scorecard.md` review. Also check:
- Every requested deliverable exists and respects limits.
- Every material number has a formula, unit, period and source/assumption.
- All citations resolve and support the claim they are attached to.
- Event dates and publication dates are not confused.
- No fabricated customer voice, interview, pilot, partnership or result.
- Root cause, recommendation, model, roadmap and KPIs are logically connected.
- Slides and spoken script agree.
- Team roles and handoffs are clear if more than one presenter is involved.
- Q&A responses match the final version of the deck.
- Sensitive or confidential case information is handled as permitted.

If any hard requirement fails, fix it before submission. Do not hide an unresolved material weakness.

As a final judge-read check, confirm that a reader can quickly identify the decision/problem, the strongest evidence for the diagnosis, why the chosen option beats a credible alternative, the quantified impact, the first implementation step and the main trade-off or guardrail. This is a quality check against the actual rubric, not a claim that any answer guarantees a win.


## v0.11.0 Tactical Checkpoints (Conditional Candidate Additions)

Apply these checks alongside Phases 0–10 when relevant to the competition format and permitted by official rules (sources: `references/winner-research-register.md`, YT-01–YT-07; all marked Candidate Level 3–4):

- **Phase 0 additions — Launch cues, printout & immersion:**
  - Record any subtle priorities emphasized in the company's launch session (e.g., sustainability, margin protection, speed) in `templates/case-intake.md`.
  - Keep a clean reference copy of the original brief (digital or printed) and re-read it at least **3 times** to catch explicit data points and hidden sub-problems (e.g., protecting brand image, keeping CapEx low, preserving autonomy) before assuming data is missing.
  - When timeline permits (e.g., multi-week rounds), spend the initial 1–2 days strictly on problem comprehension before proposing solutions.
  - Ask the sponsor/alumni for clarification **only** when official competition rules permit contact.

- **Phase 3 additions — Secondary → Primary → Secondary loop:**
  - Start with secondary research (annual reports, government/regulatory data, consulting industry reports such as Bain/BCG/EY/PwC, Euromonitor if accessible, vertical articles).
  - Run permitted primary research matched to the domain: structured pricing/WTP surveys (e.g., Google Forms for quantitative willingness-to-pay) **and/or** live stakeholder conversations/point-of-purchase observation/campus simulations with permitted photo/video proof.
  - Loop **back** to secondary research to cross-check and reconcile surprising primary findings.
  - **3-Question Validation Pitch:** where feasible, return to your primary sample with your draft solution and ask: (1) *Does this really solve your problem?* (2) *Would you adopt it (yes/no)?* (3) *What concerns do you have?* Summarize real answers transparently (no invented quotes).

- **Phase 4 addition — Composite Customer Persona guardrail:**
  - When a persona helps illustrate demand on a slide, include: fictional name, age, location, income tier, preferences, and concrete behaviors.
  - **Mandatory label:** mark any fictional persona `ILLUSTRATIVE / COMPOSITE` unless derived verbatim from documented real interviews, and never cite it as primary evidence in `evidence-ledger.md`.

- **Phase 5 addition — Solo-first ideation, Hero Solution filter & 4-part litmus test:**
  - For teams, run **solo brainstorming first** before group convergence to reduce anchoring.
  - Compare **three credible options** by default (two only if strictly binary), then filter ideas against the 4-part litmus test: **Feasible** (available funds), **Realistic** (current tech/capability), **Brand/Context-Aligned**, and **Scalable** (geography + phased rollout).
  - Narrow the final *recommendation* to **1–2 Hero Solutions** with an explicit defense of why weaker/overlapping ideas were cut (unless the brief mandates multi-vertical or phased portfolio coverage).

- **Phase 7 addition — Day-1 implementability & Second-Order Problem Predictor:**
  - Apply the **next-day test**: *Could this be started realistically if you joined the company tomorrow?*
  - Run the **Second-Order Problem Predictor**: *"If our primary solution succeeds, what new problem(s) will it create (e.g., capacity bottleneck, brand dilution, CapEx spike, regulatory exposure, loss of autonomy), and what safeguard addresses each?"*

- **Phase 9 addition — Judge-type calibration, Q&A ownership & live-viewing capture:**
  - Calibrate emphasis to the **judge profile** (Academic/Professor → clear frameworks & methodology; Industry Executive/CXO → economics, break-even, Day-1 execution; Founder → high factual certainty & business-model realism).
  - Pre-assign Q&A ownership across teammates, including a **dedicated finance owner** who can defend every assumption and formula.
  - For high-stakes finals, brainstorm **30–50 likely panel questions** covering weaknesses and unit math, and rehearse live delivery **3+ times** against a strict timer.
  - When competition rules allow watching earlier finalists, note recurring judge questions and address them proactively.

- **Phase 10 addition — 30-second layman gate & 6-point final QC:**
  - **30-Second Layman Comprehension Gate:** confirm a non-MBA/non-specialist reader can grasp *what is recommended, why it works, and how it creates value* within 30 seconds of reading the opening/Executive Summary.
  - **"Plumbed numbers" sanity check:** independently recalculate unit math (watch unit traps such as monthly × 12 vs. annual totals), and run `scripts/check_evidence_ledger.py` and `scripts/reconcile_deliverable.py`.
  - **6-point proofreading checklist:** (1) grammar, (2) typos, (3) box alignment & formatting, (4) source citations on every material claim, (5) end-to-end slide-to-slide story flow (zero disconnected slides), and (6) third-person / fresh-eyes review.


## v0.12.0 Evidence, Scoping & Citation Hygiene Addendum (SM-01, Candidate Level 3)

- **Phase 1 addition — Narrow-scope wedge:** When a brief is deliberately broad or open-ended, deliberately choose **one defensible slice** where your team can reach primary-source depth rather than surveying everything thinly. Justify why that slice is highest leverage.
- **Phase 3 addition — Official data first & gap triangulation:** For India cases, pull free authoritative data first (**MOSPI, RBI, NITI Aayog, World Bank, IBEF Research**). For policy/regulatory cases, read the **actual treaties, Acts, or circulars** directly instead of blog summaries. For any headline market size, pull **two independent sources** and explain any gap between them.
- **Phase 8 & 10 addition — 3 citation hygiene checks:** (1) Never cite a paywalled chart (`Statista`, `Gartner`, etc.) you could not open; (2) Label consulting/analyst forecasts explicitly as `est.` with publisher & year; (3) Put a consistent `Source: <Publisher>, <Year>` line under every chart and data table.
## v0.14.0 Deck Craft, Ideation & Research Addendum

Apply these lightweight checks alongside Phases 2–10 (sources: `references/tools-and-data.md`, `references/practice-casebooks.md`, and `WP-23`–`WP-25`; all remain **Candidate** pending controlled benchmark runs):

- **Phase 2 addition — Tailored 5-step issue-tree guard:** Before applying a canned framework, restate the decision, pick the core value lever, branch into case-specific MECE drivers, prune low-impact branches early, and attach a testable hypothesis + data need to each surviving branch.
- **Phase 3 addition — PDF-first, Initiating Coverage & Industry One-Pager:**
  - Use `[topic] filetype:pdf` (or `"pdf"`) and `"initiating coverage report" [company] pdf` to pull primary white papers and brokerage deep dives instead of thin blog summaries. Reserve Google Scholar mainly for policy/econometric questions rather than fast-moving finance/pricing cases.
  - Orient on unfamiliar sectors with a 1-page cheat sheet: **revenue drivers, cost drivers, customer segments, channels, KPIs, and regulatory/macro risks**.
  - On sustainability-themed prompts, add a **triple-bottom-line / ESG overlay** (commercial viability + environmental impact + social/governance impact).
- **Phase 5 addition — Ideation toolkit & public Eliminated Solutions matrix:** When teams anchor on generic answers, run a quick **De Bono's Six Hats**, **Reverse Brainstorming**, or **SCAMPER** pass. Show rejected alternatives visibly on an **Impact vs. Feasibility 2×2 matrix** (Quadrant Rule) so judges see why weak options were cut before Q&A begins.
- **Phase 8 addition — Storyboard flow, rhetoric & wrap-up (`RRRN`):**
  - **Outline-only storyboard test:** Read *only* the slide action titles top to bottom. If they do not tell a connected argument as bullet points, fix the logic before building visuals.
  - **Foreshadowing & symmetric comparison:** Preview the structure up front, and compare competing options across identical rows/metrics so judges never hunt for missing cells.
  - **Case-type moneyshot metric:** Anchor each archetype on its decisive number (e.g., unit contribution/payback for strategy, accretion/dilution or IRR/NPV for M&A/finance, throughput/cost-per-unit for ops, CAC/LTV or incrementality for marketing, net impact per dollar for social/policy).
  - **Double synthesis:** Keep the Conclusion / Executive Wrap-Up strictly to **zero new facts**—synthesise proven insights using **`RRRN`** (**R**ecommendation, **R**easons, **R**isks, **N**ext steps).
  - *Boundary note:* Do **not** blindly copy "default to contrarian" or "100-slide target" heuristics; obey the actual brief, evidence, and slide limit.
- **Phase 10 addition — Pass/fail polish sweep:** Confirm zero leftover `TODO`, `TBD`, `Lorem`, bracketed placeholders, or mismatched `Source: <Publisher> (<domain>), accessed <Mon YYYY>` captions before freezing the final deck.
