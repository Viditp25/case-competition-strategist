# Competition delivery playbook

This file contains team coordination, tool selection and default deliverable design procedures owned by Execution.

## 8. Teamwork and time-pressure protocol

For team competitions, recommend role allocation according to actual team strengths and the rubric, not rigid job titles. Useful workstreams include:
- Case framing / strategy integration.
- Research / customer and competitor insight.
- Financial and quantitative analysis.
- Operations / implementation / risk.
- Storyline / slide production / presenter coordination.

Avoid parallel work before the team agrees on the decision question and issue structure. Ask members to generate initial views independently before group convergence when anchoring risk is high. Agree on a decision owner/editor who integrates the final answer.

Before the actual competition, run at least one practice case using the expected time and submission conditions where feasible. Agree informal roles, preferred working styles, decision rules, presentation handoffs and conflict resolution.

Under extreme time pressure, reduce breadth, not integrity: solve the most material issue, verify the critical numbers, produce a coherent recommendation, state assumptions and prepare for the highest-risk questions. Do not pretend to have completed research that time did not permit.

## 9. Tools and tool-use rules

Consult `references/tools-and-data.md`. Choose tools to fit the question:
- Browser/research: official company, government, regulatory, industry, academic and credible news sources.
- Spreadsheet: fast operating models, scenario/sensitivity analysis, financial statements, Solver/linear optimisation where applicable.
- Python/R/SQL: large or messy datasets, statistical tests, forecasting, segmentation, optimisation or reproducible analysis when genuinely needed.
- Visualisation: charts that reveal a decision-relevant insight, not decoration.
- Slides: PowerPoint/Google Slides or the mandated platform; build from a storyboard.
- Primary research: interviews, surveys, observation or prototype tests only when allowed.

Do not claim a specific software package was used by a winner unless a source explicitly says so. Clearly distinguish observed winner practices from your recommended tool stack.

## 10. Default response format

Unless the user asks for another format or the rules prescribe one, deliver:

1. **Case classification and decision question**
2. **Executive recommendation**
3. **Root-cause diagnosis and strongest evidence**
4. **Relevant market/customer/competitor/stakeholder insights**
5. **Options considered and why the recommendation wins**
6. **Financial/business case with assumptions and sensitivities**
7. **Implementation roadmap, owners, KPIs and risks**
8. **Presentation storyline / slide plan**
9. **Judge Q&A and strongest counterarguments**
10. **Source ledger, assumptions and unresolved gaps**

For a first-round short submission, provide only what the competition asks for. Keep supporting analysis in an appendix or internal notes when allowed.


## 11. Conditional deck, video, and team-delivery presets (v0.11.0)

*Always obey the competition's actual official rules first. The presets below are illustrative starting points drawn from candidate winner accounts (`references/winner-research-register.md`, YT-01–YT-07).*

### Round-specific format presets (illustrative only)
- **Screening / Submission-only (e.g., 1–3 slides):** Self-explanatory narrative with graphs, pie charts, infographics, clear action titles or bottom takeaways, and zero speaker dependency. Place raw calculations and source proof in an allowed appendix or footnotes.
- **Deep-dive round (e.g., 5+ slides):** Add an Executive Summary slide, current-scenario competitor benchmarks, solution/pricing backed by permitted primary research, quantified financial forecast (unit math, break-even, and NPV/IRR/payback *only when inputs support them*), bifurcated investment needs, and appendix proof.
- **Finals / Live pitch + video:** Rehearse 3+ times to finish slightly inside the hard cutoff. Use progressive-reveal animations so judges focus on one section at a time. If a short vertical video reel (e.g., 1 minute) is required, lead with a **5–8 second opening hook** stating the problem tension and payoff.

### Visual hierarchy & density rule (resolves dense vs. clean trade-off)
- **Submission-only decks:** Higher information density is acceptable *only* when organized cleanly with grids, aligned boxes, and infographics—zero filler, zero unreadable walls of prose.
- **Live-presentation decks:** Keep slides cleaner and visually focused with step-by-step reveal; narrate nuance verbally so the audience stays locked onto the story.
- **Palette & diagrams:** Use **one minimalist palette** (host-company brand palette when appropriate), avoid rainbow accents, and use **value-chain flowcharts** (e.g., *idea → manufacturing → packaging → delivery*) to make operations concrete.

### Tangible prototype / "wow factor" options (capability-based, AI-rule gated)
When permitted by competition rules *and* backed by a solid foundational "why", consider one lightweight visual differentiator:
- Concept product/service mockup image(s).
- Short concept walkthrough video.
- Clickable low-fidelity prototype web page or interactive calculator.

### 4-person role split & submission discipline
- **Suggested 4-track split** (adjust to actual team strengths): (1) story flow & integration, (2) research & primary proof, (3) financial/data modeling (dedicated finance Q&A owner), (4) deck visual design & prototype.
- **Submission buffer:** Aim to freeze and submit **a few minutes before the hard cutoff** (e.g., T–4 minutes on an 11:59 PM deadline) after completing the 6-point proofreading pass and `scripts/reconcile_deliverable.py`.
## 12. Deck-polish, Single-Slide Mode & practice resources (v0.14.0)

- **Single-Slide Mode:** When a user asks to upgrade or critique just one slide, skip the 10-section full-case report and deliver: (1) sharper action title, (2) recommended visual layout (respecting the **Quadrant Rule**: max 4 clean zones per dense slide), (3) one-line bottom takeaway, (4) matched layout from `references/slide-archetypes.md`, and (5) `Source: <Publisher> (<domain>), accessed <Mon YYYY>` caption check.
- **Double synthesis & polish sweep:** Zero new data points on the final closing slide (`RRRN`: Recommendation, Reasons, Risks, Next steps), and zero `TODO`, `TBD`, `Lorem`, or unreplaced placeholders anywhere in the deck.
- **Optional AI/visual workflow:** See `references/tools-and-data.md` for capability-aware guidance on Elicit AI, NotebookLM, Napkin AI, Flourish, Flaticon, and the Quadrant Rule (always gated by official competition AI rules).
- **Practice mode directory:** In `PRACTICE` mode, point users to `references/practice-casebooks.md` (Unstop, Dare2Compete Archives, B-school case challenges, and 4 shared Drive folders covering Postgrad, Undergrad, International Casebooks, and `RCS GUESSTIMATE BOOK.pdf`—prep only, never live-case evidence).

- **Red-team audit:** When reviewing a finished draft deck, apply `references/red-team-rubric.md` (prioritize the top 3–5 fixes; never nitpick taste).
