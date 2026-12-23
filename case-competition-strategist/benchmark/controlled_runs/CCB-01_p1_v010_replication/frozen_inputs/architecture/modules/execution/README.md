# Execution component — operational specification

**Component ID:** EXE-01  
**Role:** Convert an approved strategy into the exact requested artifact while preserving traceability. It does not decide whether the strategy is correct.

## Inputs
- Approved Reasoning output and red-team disposition.
- Competition rules, rubric, format, time/slide/page/word limits and deadline.
- User's requested tone, audience, brand and file format.
- Evidence ledger, assumptions register, risk/KPI/implementation details.

## Workflow
1. Confirm the deliverable type and hard limits. If rules conflict with a requested format or content, rules take precedence.
2. Map every rubric criterion to a section, slide, visual or spoken moment.
3. Select the matching template; remove irrelevant sections rather than filling space.
4. Build a single decision-led storyline: context → insight → choice → value → execution → risk → ask.
5. Keep one principal message per slide/page. Use charts only when the underlying data supports them.
6. Preserve citations, dates, units, assumptions and uncertainty labels when compressing content.
7. Create speaker notes, appendix, Q&A bank or model only when required or useful within constraints.
8. Run a compliance and completeness check against the original instructions.
9. Package editable source files where possible and include a concise handoff note.

## Required templates
- `templates/case-intake.md`
- `templates/evidence-ledger.md`
- `templates/judge-scorecard.md`
- `templates/presentation-storyboard.md`

## Output
The requested artifact plus a source/evidence ledger, assumptions register, compliance checklist and version metadata where appropriate. Never add new factual claims during formatting.

## Quality gates
- All explicit deliverable requirements met.
- Slide/page/word/time constraints respected.
- Every material claim traceable.
- Recommendation and numbers consistent across main deck, appendix and Q&A.
- Clear action/owner/timing/KPI and explicit decision ask.
- No unsupported visual, fabricated quote or misleading chart scale.

## Independent tests
- Constraint test: verify counts and format mechanically where possible.
- Traceability test: sample material claims back to source ledger.
- Consistency test: reconcile all repeated figures and dates.
- Usability test: a reader can identify the recommendation and requested decision quickly.
- Fidelity test: formatting introduced no new claims or changed meaning.


**Delivery procedure:** See [`competition_delivery_playbook.md`](competition_delivery_playbook.md) for teamwork, tool selection and default output design.
