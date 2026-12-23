# Reasoning component — operational specification

**Component ID:** REA-01  
**Role:** Diagnose the decision, compare options and produce a defensible recommendation. It consumes evidence; it does not own the source library.

## Inputs
- Locked brief, rules, rubric, constraints and deliverable requirements.
- Frozen case facts and Knowledge evidence pack.
- Optional Intelligence patterns, each with scope, confidence and provenance.
- Quantitative inputs, units, time periods and explicit data gaps.

## Workflow
1. **Decision frame:** state who must decide what, for whom, by when, under which constraints, to move which outcome and guardrails.
2. **Fact discipline:** tag every important statement as case fact, external fact, assumption, estimate, inference or recommendation.
3. **Archetype and domain:** classify the decision and activate relevant playbooks without forcing a generic framework.
4. **Hypotheses:** create a small ranked set of plausible causes or strategic explanations. For each, state supporting evidence, disconfirming evidence and a test.
5. **Diagnosis:** trace symptoms to mechanisms and root causes. Do not confuse correlation, management narrative or industry convention with causality.
6. **Options:** develop at least three materially different options when the decision allows; include status quo/do-minimum where relevant. Avoid straw-man alternatives.
7. **Decision criteria:** use the actual judging rubric and sponsor priorities. If weights are absent, propose provisional weights and label them as assumptions. Test weight sensitivity.
8. **Economics:** show formulas, units, timing, source inputs and assumptions. Use scenarios/ranges and sensitivity tests; do not invent precision.
9. **Feasibility:** test capabilities, operating model, capital, talent, technology, regulation, customer adoption, partners and sequencing.
10. **Stakeholders and risk:** identify winners, losers, adoption barriers, externalities, mitigations, leading indicators and stop/go triggers.
11. **Recommendation:** state the choice, why it wins against alternatives, what must be true, what would change the decision and a fallback.
12. **Red-team:** write the strongest opposing case, identify fragile assumptions and revise once where evidence supports revision.

## Output contract
Return: decision statement; rubric map; hypotheses; evidence-to-claim links; diagnosis; option comparison; chosen strategy; calculations; implementation; stakeholder impacts; risk register; KPIs; uncertainty register; strongest objection and response.

## Quality gates
- Recommendation follows from evidence and criteria.
- At least one credible alternative is fairly assessed.
- Arithmetic is reproducible and units/time periods align.
- Unverified root causes remain hypotheses.
- Every strategic pillar has an owner, action, timing, resources, KPI and risk.
- Intelligence patterns are treated as hypotheses, not commands.

## Independent tests
- Counterfactual: does the recommendation change when a key assumption changes?
- Evidence traceability: can each material conclusion be traced to evidence or a labelled assumption?
- Alternative fairness: are alternatives credible and comparable?
- Calculation reproducibility: independently recompute key figures.
- Red-team robustness: strongest objection is answered or reflected in the plan.


**Detailed procedure:** See [`case_solving_playbook.md`](case_solving_playbook.md) for the full intake, classification, diagnostic, research, option, financial, implementation, narrative, judge-review and QA workflow.
