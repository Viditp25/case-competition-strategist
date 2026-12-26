# Intelligence — candidate winner-pattern register (WP-series)

**Status:** CANDIDATE. Not tested. Not approved. Not used by the released skill until it passes the lifecycle in `README.md` (candidate → tested → approved).

**Sources:** `references/winner-research-register.md` (IDs A1–D). Evidence levels follow the hierarchy in `README.md`:
1. Independently scored, repeatable benchmark evidence.
2. Multiple independent winner artifacts plus corroborated organiser/judge criteria.
3. Official winner explanations or judge interviews (self-reported).
4. Single winner stories, blogs, videos, press (hypothesis-generating only).

**Standing bias warning for every pattern below:** winner accounts come from a self-selected group. Winners who describe a habit are not a random sample of finalists, and no source in this register compares winners with non-winners. A pattern here means "winners report this," not "this caused a win."

## Pattern register

| ID | Candidate pattern | Origin sources | Evidence level | Counter-evidence / alternative explanation | Transfer test needed | Status |
|---|---|---|---|---|---|---|
| WP-01 | Solve the brief's explicit requirements before any extra analysis. | C3; organiser rules A1, A3 | 2 (organiser rules support it; blog states the principle) | Extra analysis may be what separates strong entries in some competitions. | Compare requirement-first vs. broader scope on 3 past cases with rubrics. | Candidate |
| WP-02 | Define the real decision in one sentence before diagnosing; separate symptom from root cause. | B13 (organiser press release); C3; B11 (blog) | 2–3 | Blog and organiser language can be generic. "First principles" is a branding term. | Test whether the decision statement changes the recommendation on past cases. | Candidate |
| WP-03 | Commit to one recommendation and explain why it beats alternatives. | C1, C2; A2 (rubric scores alternatives) | 3–4 | Some rubrics reward a comparison of several credible options. The roadmap and the test prompt disagree on the count (two vs. three). | Resolve the option-count standard first (open decision). | Candidate, blocked on option-count decision |
| WP-04 | Make the recommendation practical: owners, phases, resources, KPI, stop gate. | A1 (organiser requires implementation and financial projections); C2 | 2 | Judges may penalise detail that is not grounded in the case facts. | Check that implementation detail cites case facts, not invented ones. | Candidate |
| WP-05 | Prepare for Q&A; defend each decision with evidence. | A2 (judge-question responses scored); A3 (Q&A after each presentation); B6 (team prepared to explain decisions) | 2 | Q&A performance may depend on speaker confidence, not the quality of the analysis. Not separated in the sources. | Score Q&A and analysis separately in blind review. | Candidate |
| WP-06 | Test the brief's premise before accepting it. | B1 (SAF winners: challenged the EV-only assumption) | 4 | Challenging a premise can look bold and still be wrong. One winner account. | Check whether premise challenges are scored or penalised on past rubrics. | Candidate, low |
| WP-07 | Team operating rules: early roles, one shot-caller, consensus rule, peer mock cases. | B2, B5, B6, B7, B9, B14 (six winner accounts) | 3 | All self-reported. Several winners also had prior experience. Mixed-background teams (B5) and single-background teams (B6) both won. | Not testable on judge scores alone. Track only as team-practice guidance. | Candidate, guidance only |
| WP-08 | Use the case author or sponsor to clarify the brief, where the rules allow. | B10 (IIM Kozhikode TBLA winners) | 4 | Some competitions prohibit contact with sponsors. Clarifying questions can also be answered by the brief itself. | Check the rules first in every case (Execution module). | Candidate, rules-gated |
| WP-09 | Build the storyline from action titles that state the conclusion. | B4 (Wharton: storyline template); C2, C5 | 3–4 | Storytelling claims from C4 are unsupported (see register D). | Compare action-title decks vs. topic-title decks on blind review. | Candidate |
| WP-10 | Link every material claim to a source, calculation or labelled assumption. | C5; A1 (organiser: "support all points with data") | 2 | Over-citation can clutter slides. | Measure unsupported-claim count in blind review. | Candidate |
| WP-11 | Start from prior-year or practice prompts from the same competition. | B3 (HKUST reused a prior-year prompt in practice) | 4 | One account. Prior prompts may differ from the current year. | Low-priority; practice only. | Candidate, low |
| WP-12 | Prepare fallback plans for the delivery format (in person, video, online). | B9 (ANU online event); A3 (video round in some formats) | 3 | Operational, not strategic. | Not a scored pattern; checklist only. | Candidate, guidance only |

## Rejected or unsupported claims (do not reintroduce)

- "About 70% of judges say presentation quality heavily influences scoring" (from a guide; no survey named). **Rejected.**
- "Kellogg research shows storytelling wins" (C4; no study named). **Rejected.**
- Indicative judging weights from C7 (presentation 10%, Q&A 5%, etc.). Not official. Use only the weights in the specific competition's own rules.
- "Winners are ahead because they use a specific skill." No source supports this. **Rejected.**

## Niche triggers (scoped patterns, not playbooks)

Each trigger is a scoped pattern with its own evidence level. A niche activates only when the case matches its trigger words **and** the user names it or the classification in `AUTO` mode is confident. Without evidence, the skill uses universal mode and says so.

| ID | Niche | Trigger words | Scoped pattern | Evidence level | Status |
|---|---|---|---|---|---|
| NP-HC | Healthcare / pharma | health, pharma, patient, clinical, launch | Frame recommendation around a patient journey or composite patient; ground economics in payer and commercial reality; expect clinical or executive judges. | 3–4 (B8 winner account; A4 organiser: judges from healthcare firms) | Candidate |
| NP-DPI | Digital public infrastructure / fintech policy | DPI, consent, regulation, Account Aggregator, governance, data | Judged on the problem, a credible business case, value created, and handling of consent, data use, user control and stakeholders. Track structure may apply. | 3 (B12 press with professor's stated criteria; one inaugural event) | Candidate |
| NP-STR | Corporate strategy / turnaround | turnaround, restructuring, renewal, strategy | Test the premise; make trade-offs explicit; include financial projections. | 2–3 (B1, A1) | Candidate |
| NP-OPS | Operations / supply chain | supply chain, logistics, integration, sourcing | Test feasibility and synergy; ground data in the company's own disclosures. | 4 (B10) | Candidate, low |
| NP-FIN | Finance / M&A | M&A, valuation, deal | Use the existing GCCH calibration in the Reasoning module. Small sample (three decks). Financial modelling competitions are a separate format. | Internal calibration only | Existing, caveated |
| NP-SOC | Social impact / sustainability | impact, sustainability, ESG, social | **No pattern.** The Oikos case-writing competition found in one search is a case-writing event, not a presentation competition, and is not in the register; it does not count. Use universal mode. | None | Not activated |

## Design decision ED-01 — emotional support (not a winner pattern)

The skill does **not** infer the emotional state of judges, teammates or anyone else from text, voice or video. No source in this register supports reliable inference, and it is intrusive.

The skill may:
- Coach the presenter's own preparation (rehearsed opening, plan for a hard question, pre-pitch routine), after asking the user how they feel and responding to what they state.
- Offer a conflict protocol for teams: state the claim, name the evidence, then decide by vote or the shot-caller.
- Step out of case work if the user describes serious distress, and suggest talking to someone they trust, a campus counsellor or a support line. Do not try to coach through it.

## Lifecycle actions required before any candidate becomes approved

1. Transfer test on at least three past cases with official rubrics, not used to derive the pattern.
2. Blind review under the controlled protocol.
3. Record counter-examples and failures.
4. Owner and review date assigned.


## v0.11.0 conditional winner-pattern candidates (from YT-01–YT-07)

All entries below remain **CANDIDATE** (Evidence Level 3–4, self-reported or channel-featured accounts; no controlled benchmark runs yet). Source IDs refer to `references/winner-research-register.md`.

| ID | Candidate pattern | Origin sources | Evidence level | Counter-evidence / boundary | Transfer test needed | Status |
|---|---|---|---|---|---|---|
| WP-13 | **Second-order problem predictor:** ask "If our primary solution succeeds, what new problem does it create (e.g. brand dilution, CapEx spike, regulatory loss of autonomy), and how do we mitigate it?" | YT-02 (hypothetical), YT-06 (Amazon loss critique) | 4 | No real-world winning case example in the batch; only a teaching example and a loss critique. | Compare risk/depth rubric scores on 3 past cases with vs. without explicit second-order mitigation. | Candidate |
| WP-14 | **Judge-panel calibration:** tailor emphasis to panel type (academic/professor → frameworks & rigor; industry/CXO → economics & Day-1 execution; founder → high certainty & business-model realism). | YT-05, YT-06, YT-07 | 3–4 | Mixed panels require both rigor and commercial clarity; never drop economics for academics. | Test framing variations on mixed vs. executive rubrics. | Candidate |
| WP-15 | **Conditional Hero Solution focus:** narrow brainstormed ideas to **1–2 Hero Solutions** to protect Q&A depth and CXO bandwidth—*unless* the brief explicitly mandates multi-vertical or phased portfolio coverage. | YT-03 (multi-vertical exception), YT-05, YT-06, YT-07 | 3–4 | Multi-vertical briefs (e.g. GOAI) reward covering every requested vertical. | Compare 1–2 Hero vs. 3+ equally weighted recommendations on blind review. | Candidate |
| WP-16 | **Field proof beyond surveys:** match primary research to the case—use structured pricing/WTP surveys where quantitative validation matters, and live stakeholder observations/stalls (with permitted photo/video proof) for B2C behavior. | YT-02, YT-03 (~100 Forms), YT-04, YT-06 (campus stall) | 3–4 | Short sprints or remote cases may prohibit physical fieldwork; never invent proof. | Measure credibility scores with vs. without documented field evidence. | Candidate |
| WP-17 | **30-second layman comprehension gate:** a non-specialist judge should grasp the recommendation, mechanism, and value within 30 seconds of viewing Slide 1 / Executive Summary. | YT-02 | 4 | Highly technical finance/analytics rounds still need dense appendix proof. | Test opening-slide clarity ratings across non-domain reviewers. | Candidate |
| WP-18 | **Tangible concept prototype ("wow factor"):** when AI/external tools are permitted, pair the strategy with a visual mockup, short concept video, or clickable prototype to make execution concrete. | YT-06 (NHAI finals) | 4 | Fails if the foundational "why" is weak (e.g. Malro case in YT-05) or if rules restrict AI/external assets. | Verify visual prototype never substitutes for weak unit math or missing rationale. | Candidate |
| WP-19 | **Q&A ownership & live-viewing capture:** assign question categories in advance (including a dedicated finance owner), rehearse 3+ times to time cutoff, and—when permitted to watch earlier finalists—note recurring judge questions. | YT-03, YT-05, YT-06, YT-07 | 3–4 | Live viewing is not always allowed; over-rehearsing scripted lines can hurt adaptability. | Checklist/practice guidance only; score Q&A defense separately. | Candidate |

### Option-count resolution (unblocks WP-03)
- **Comparison stage:** evaluate **three credible options** by default (including status quo/do-nothing when appropriate). Use **two options** only when the prompt is strictly binary.
- **Recommendation stage:** commit to **1–2 Hero Solutions** (per WP-15) unless the brief explicitly mandates multi-vertical or phased coverage.


## v0.12.0 conditional winner-pattern candidates (from SM-01)

All entries below remain **CANDIDATE** (Evidence Level 3, derived from public briefing & open Research Library; no controlled benchmark runs yet). Source ID refers to `references/winner-research-register.md`.

| ID | Candidate pattern | Origin source | Evidence level | Counter-evidence / boundary | Transfer test needed | Status |
|---|---|---|---|---|---|---|
| WP-20 | **Narrow-scope wedge:** in open-ended briefs, pick one defensible slice (e.g., 1 country pair, 1 company's FX exposure, 1 app) so a small team can out-research bigger ones. | SM-01 | 3 | Fails if the brief explicitly requires broad portfolio or multi-geography coverage. | Compare narrow vs. broad scope rubric scores on 3 open-ended past cases. | Candidate |
| WP-21 | **Triangulate & explain the gap:** back every headline market size with **2 independent sources** and explicitly note why they differ (e.g., IBEF vs. Invest India). | SM-01 | 3 | Single authoritative government release may exist with no equivalent second source; label that explicitly. | Measure unsupported-claim and Q&A pushback count in blind review. | Candidate |
| WP-22 | **Citation & primary-document hygiene:** start India cases with free official data (MOSPI, RBI, NITI Aayog, World Bank, IBEF); read primary treaties/circulars directly for policy cases; never cite unopened paywalled charts; label forecasts `est.` + forecaster; put `Source: <Publisher>, <Year>` under every chart. | SM-01 | 3 | Dense chart captions must stay concise on small slide limits (e.g., 1–3 sliders). | Audit citation-completeness error rate across 3 blind-reviewed decks. | Candidate |
## v0.14.0 conditional winner-pattern candidates (deck craft, research & ideation)

All entries below remain **CANDIDATE** (Evidence Level 4, practitioner/deck-corpus patterns; no controlled benchmark runs yet).

| ID | Candidate pattern | Origin source | Evidence level | Counter-evidence / boundary | Transfer test needed | Status |
|---|---|---|---|---|---|---|
| WP-23 | **Outline-only storyboard flow & public Eliminated Solutions matrix:** verify slide action titles read as a coherent argument before designing slides, and display rejected options on an Impact vs. Feasibility 2×2 matrix (Quadrant Rule) to pre-empt Q&A. | Practitioner deck craft (v0.14.0) | 4 | Tight 1–3 slide screening rounds may lack space for a dedicated eliminated-solutions slide; fold into 1 compact quadrant or appendix. | Compare Q&A pushback & narrative-flow scores across 3 past cases. | Candidate |
| WP-24 | **Foreshadowing, symmetric comparison, double synthesis & moneyshot metric:** preview deck structure up front, compare options on identical attributes, highlight the archetype's decisive metric, and keep the conclusion strictly to zero new facts (`RRRN`). | GCCH deck-corpus patterns & *Yale 2013* (original synthesis, v0.14.0) | 4 | Do **not** blindly copy "default to contrarian" or "100-slide target" heuristics; always respect the actual brief and slide cap. | Test blind-review clarity and judge comprehension on Executive Summary + closing slide. | Candidate |
| WP-25 | **PDF-first, Initiating Coverage & industry one-pager orientation:** search `[topic] filetype:pdf` and `"initiating coverage report" [company] pdf` before blog articles, and build a 6-item sector cheat sheet (revenue, cost, segments, channels, KPIs, risks) before modelling. | Research practitioner heuristics & IIMA/IIMB/DTU overview format (v0.14.0) | 4 | Brokerage reports reflect sell-side opinions and cutoff dates; always check publication date and primary filings. | Audit source quality and time-to-orientation on 2 unfamiliar-sector cases. | Candidate |
