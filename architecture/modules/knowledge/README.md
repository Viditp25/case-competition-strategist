# Knowledge component — operational specification

**Component ID:** KNO-01  
**Role:** Curate and retrieve trustworthy, time-valid knowledge. It supplies evidence, never the case recommendation.

## Inputs
- Case ID, decision question, domain/archetype, geography, stakeholders and time horizon.
- Case cutoff date (mandatory for historical cases; otherwise `current`).
- Competition source restrictions and requested research depth.
- Query plan from Reasoning or the orchestrator.

## Workflow
1. Convert the decision into focused research questions; prioritise questions that could change the decision.
2. Search primary sources first: filings, annual reports, official statistics, regulators, company releases, court/regulatory documents and original research. Use credible secondary sources for context and triangulation.
3. Capture each material claim as a separate knowledge item. Inspect the cited source itself and record its exact section/table/page or exhibit where available, publisher, publication date, source type, relevant period, geography, retrieval date, cutoff eligibility and limitations. Capture the source's definition, population, denominator and unit so similarly named measures are not conflated. Never invent a page number or rely on a secondary source's page locator as if it were verified in the primary source.
4. Triangulate material claims where feasible. Preserve conflicting evidence rather than forcing consensus.
5. Rank evidence by relevance, authority, recency and directness. Distinguish reported fact, company assertion, analyst estimate, expert opinion and user-generated content.
6. Exclude post-cutoff information from historical-case analysis. If a source is undated or the date cannot be verified, label it and do not use it as decisive evidence.
7. Return an evidence pack plus gaps, not a strategy recommendation.

## Output
Use `schemas/knowledge-item.schema.json`. Each item includes a stable ID, atomic claim, source metadata, scope, reliability, cutoff status, confidence and limitations. Include a short retrieval summary and unanswered research questions.

## Quality gates
- No citation without a source actually inspected.
- The source's scope and definition match the claim; similar labels do not establish equivalent measures.
- Every exact section/table/page cited was confirmed in the inspected document. If not, label the locator unknown and keep the claim qualified.
- No fabricated URLs, dates, quotes, interviews, survey results or market statistics.
- Separate source publication date from the period the source describes.
- Do not present a company forecast as an independently verified outcome.
- Do not treat search-result snippets as sufficient evidence for material claims.
- State when evidence is insufficient and what source would resolve the gap.

## Failure handling
If browsing or source access is unavailable, state that clearly and work only from supplied material. If sources conflict, show the conflict and its decision relevance. If the cutoff is unclear, ask one essential question or proceed with an explicit provisional cutoff.

## Independent tests
- Provenance completeness: every material claim has a traceable source.
- Cutoff test: post-cutoff sources are excluded from historical recommendations.
- Conflict test: contradictory sources remain visible.
- Retrieval test: top evidence directly answers the research question.
- Unsupported-claim test: remove or label claims without evidence.


**Domain activation:** See [`domain_activation.md`](domain_activation.md) and `references/niche-playbooks.md` for domain-specific playbook selection.
