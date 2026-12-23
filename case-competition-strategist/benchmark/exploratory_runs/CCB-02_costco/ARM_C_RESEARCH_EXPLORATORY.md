# CCB-02 Costco — Arm C research-led candidate output (exploratory, not isolated)

**Information cutoff:** 19 April 2024  
**Provenance:** P1 case packet is a concise reformatting of the public 2024 UW Foster student charge; not the complete original competition materials.  
**Validity warning:** Research was cutoff-controlled, but this output was created in the same conversation as other project work. It is not a genuinely fresh primary-model context, and the red-team review below is internal rather than an independent model session. Do not count it as a controlled Arm C result.

## 1. Executive recommendation

**Prioritise Brazil for the first full feasibility and investment process; retain the UAE as a credible fallback/second entry; defer physical entry into India until the ownership and sourcing design is legally cleared.** Brazil combines a much larger potential consumer base with a familiar value-oriented cash-and-carry retail environment, making it the strongest potential platform for a scaled membership warehouse network. But entrenched incumbents and complex indirect taxation make a rapid multi-store rollout unattractive. The UAE offers higher average purchasing power and a more straightforward foreign-ownership framework, but its 9.5 million population limits network scale and major grocery retailers are already established. India has substantial long-term potential, but the 51% government-route cap for multi-brand retail, minimum investment, backend infrastructure and local sourcing conditions materially complicate Costco's standard model. Release capital in stages and approve only one flagship pilot after local membership economics and site-level returns are demonstrated.

## 2. Decision, objective and constraints

- **Decision-maker:** Costco's executive team / international investment committee.
- **Decision:** whether, where, when and through what entry mode to expand into India, Brazil and the UAE.
- **Primary archetype:** international market selection and geographic expansion.
- **Secondary overlays:** membership business model, retail format transfer, supply chain, regulation, real estate, finance and stakeholder management.
- **Objective:** maximise risk-adjusted long-term store and membership contribution while preserving Costco's low-price, high-volume, membership-led model.
- **Cutoff:** 19 April 2024. Later sources and outcomes excluded from evidence.
- **Constraints:** no invented store economics; no assumption that population/GDP alone equals addressable demand; no claim that a local partner is legally mandatory in Brazil or UAE.
- **Official rubric:** no numeric competition-specific scoring weights are supplied in the benchmark packet. The internal cross-case rubric is diagnostic only.

## 3. Diagnosis: what determines success?

### Hypothesis 1 — Member density and repeat behaviour are the economic engine

Costco's 2023 annual report describes a model built around low prices, a limited selection of branded/private-label products, high sales volumes, rapid inventory turnover, volume purchasing and efficient distribution. The company reported 861 warehouses at 3 September 2023, $237.7bn net sales, $4.58bn membership fee revenue and a 90.4% worldwide renewal rate. Merchandise gross margin was 10.57%; membership is integral to profitability. This is a low-margin, high-throughput system—not simply a large supermarket. **Implication:** local market attractiveness must be measured by paying member density, repeat visits and basket economics, not headline GDP. (Costco 2023 Annual Report, 7 Dec 2023: https://www.sec.gov/Archives/edgar/data/909832/000090983223000060/cost2023annualreport.pdf)

### Hypothesis 2 — Brazil has the best scale and format adjacency, but execution risk is high

The World Bank's Spring 2024 Macro Poverty Outlook (April 2024) estimated Brazil's 2023 population at 204.1m, GDP at US$2.1735tn and GDP per capita at US$10,646.8. It reported 2023 real GDP growth of 2.9% and 4.6% inflation, while forecasting slower 2024 growth and noting that a major indirect-tax reform had been adopted in 2023. The IMF's July 2023 Article IV had earlier described resilient agricultural output but subdued manufacturing/services, slowing private consumption and falling investment, with inflation risks still relevant. This is a substantial but heterogeneous market; national averages conceal income and regional differences. The ABRAS 2023 supermarket ranking lists Carrefour, Assaí, Grupo Mateus and GPA among the largest operators. Assaí and other cash-and-carry operators validate that value-led bulk/wholesale formats are already familiar, but also indicate strong incumbency. (World Bank, Macro Poverty Outlook, Spring Meetings 2024, Brazil country note: https://documents1.worldbank.org/curated/en/099821404032410654/pdf/IDU1f73d5dc31f9ff14d891b7a8189a19a6d44c0.pdf; IMF, 31 Jul 2023: https://www.imf.org/en/news/articles/2023/07/31/pr23280-brazil-imf-exec-board-concludes-2023-art-iv-consult; ABRAS Ranking 2023: https://static.abras.com.br/pdf/smart-market-relatorio-completo-2023.pdf)

Brazil is comparatively open to most foreign investment: the Brazilian government's 2019 Investment Guide says foreign capital may enter freely without prior approval in most sectors, while noting exceptions. Retail is not identified among the listed restricted sectors in the cited passage. This supports a wholly owned subsidiary as a legally plausible route, subject to current local legal review and the precise activity. But Brazil's indirect tax system was highly complex in the pre-reform period: OECD's 2023 survey describes five main consumption taxes at federal, state and municipal levels, overlapping bases, state-level ICMS variation and cumbersome credits. For a high-volume retailer with many SKUs and interstate distribution, tax design and compliance are material operating capabilities, not back-office details. (Brazil Government, Investment Guide 2019: https://www.gov.br/turismo/pt-br/acesso-a-informacao/acoes-e-programas/programas-projetos-acoes-obras-e-atividades/portal-de-investimento/arquivos/investment-guide-to-brazil-2019-final-5-mb-1.pdf; OECD, Economic Surveys: Brazil 2023: https://www.oecd.org/en/publications/oecd-economic-surveys-brazil-2023_a2d6acac-en/full-report/component-4.html)

### Hypothesis 3 — UAE is the lower-friction learning market, but its total network ceiling is smaller

World Bank's Spring 2024 Macro Poverty Outlook lists UAE 2023 population at 9.5m, GDP at US$477.1bn and GDP per capita at US$50,128. It reports 2023 real GDP growth of 3.1%, with the non-oil sector estimated to grow 5.4%, supported in part by wholesale and retail trade. The UAE is a trade, finance and tourism hub. The 2020 amendment to the Commercial Companies Law permits 100% foreign ownership for eligible onshore activities, but strategic-impact activities and licensing remain subject to relevant authority requirements. UAE standard VAT is 5%; corporate tax began applying to financial years starting on or after 1 June 2023. **Implication:** ownership and consumer spending conditions look attractive, but a small national population and already-established hypermarket/supermarket competition mean the business case must focus on a specific catchment, not national income averages. (World Bank, Spring Meetings 2024: https://documents1.worldbank.org/curated/en/099821404032410654/pdf/IDU1f73d5dc31f9ff14d891b7a8189a19a6d44c0.pdf; UAE Government, foreign ownership: https://www.uaesupremecouncil.org/en/information-and-services/business/doing-business-on-the-mainland/full-foreign-ownership-of-commercial-companies.html; UAE Federal Tax Authority VAT guide: https://tax.gov.ae/-/media/Files/EN/PDF/Guides/Taxable-Person-Guide-June-2018.pdf)

### Hypothesis 4 — India has large demand potential but the legal model is a gating issue

India's Consolidated FDI Policy 2020 states that multi-brand retail trading has a 51% foreign-investment cap under the government approval route. It requires a minimum US$100m foreign investment; at least 50% of the first US$100m tranche must go to backend infrastructure within three years; at least 30% of manufactured/processed product procurement must be sourced from qualifying Indian micro/small enterprises; and retail outlets are limited to cities with population above one million under the stated policy, subject to state-government decisions. These are not minor paperwork items. They influence ownership, governance, supplier strategy, capital allocation and geographic rollout. The company should not assume a membership warehouse automatically qualifies for a wholesale/cash-and-carry exemption; classification requires a formal Indian legal opinion. (DPIIT, Consolidated FDI Policy 2020, effective 15 Oct 2020: https://www.dpiit.gov.in/static/uploads/2025/07/6457fc2703ee6082366c4a958b6473a8.pdf)

## 4. Comparative decision matrix

Weights are proposed management priorities, not official competition weights. Ratings are analyst judgements on a 1–5 scale; they are not observed market statistics.

| Criterion | Weight | Brazil | UAE | India | Rationale |
|---|---:|---:|---:|---:|---|
| Regulatory / ownership feasibility | 20% | 4.0 | 4.5 | 1.5 | Brazil open to most FDI; UAE full ownership for eligible activities; India MBRT constraints |
| Membership warehouse model fit | 25% | 4.5 | 3.5 | 3.0 | Brazil's value/cash-and-carry adjacency; UAE spending power but smaller scale; India needs substantial adaptation |
| Addressable market scale | 20% | 5.0 | 2.5 | 5.0 | Population/economic scale proxy only; city-level TAM still unmeasured |
| Competitive whitespace | 15% | 2.0 | 2.0 | 2.0 | All markets have established value retailers; differentiation must be tested |
| Execution and supply-chain readiness | 20% | 2.5 | 4.0 | 2.0 | Brazil tax/logistics complexity; UAE trade hub; India sourcing and regulatory complexity |
| **Weighted score** | **100%** | **74.5** | **67.5** | **55.0** | Provisional ranking, not a forecast |

**Sensitivity:** UAE can become first if Costco puts greater weight on execution simplicity and lower initial complexity, and less on network scale. India can improve only if legal structure, local supplier capacity and membership demand prove materially stronger than assumed. The ranking should be revisited after primary customer research and actual site-level cost quotations.

## 5. Alternatives and decision

1. **Brazil first, UAE second, India deferred — recommended.** Best risk-adjusted path if Brazil's pilot catchment proves member density and store economics. The large market and format adjacency justify deeper diligence despite high tax/competitive complexity.
2. **UAE first, Brazil second — fallback.** Prefer if management's main objective is to test the model with a potentially simpler ownership and logistics environment before taking on Brazil's scale and tax complexity.
3. **India first — not recommended now.** Too many legal, ownership, local sourcing and geographic constraints remain unresolved for a first launch.
4. **Simultaneous entry in all three — reject.** It multiplies fixed-capital exposure, senior management load and supply-chain complexity before a local model has been validated.
5. **No physical entry — stop option.** Preserve capital if neither Brazil nor UAE achieves acceptable membership economics or returns.

## 6. Entry mode and adaptation

### Brazil

- **Mode:** establish a wholly owned local subsidiary as the default legal hypothesis, with local executive hires and local commercial/logistics partnerships. Evaluate acquisition or minority/JV partnership only if it materially accelerates site access, distribution, tax competence or supplier relationships. A local equity partner is not assumed to be legally required.
- **Pilot:** one flagship warehouse in a carefully selected major metropolitan catchment; São Paulo is a candidate for diligence, not a pre-decided site.
- **Assortment:** locally sourced fresh food and household staples; a disciplined range of national brands; selectively imported/high-quality products; local private-label development only after quality and scale validation.
- **Operating design:** build tax, inventory, supplier and distribution controls before opening; model interstate supply routes separately.

### UAE

- **Mode:** wholly owned entity may be feasible for an eligible retail activity, subject to the relevant emirate's licensing and strategic-activity rules. Use local real-estate, logistics and supplier partners without surrendering core merchandising or membership control.
- **Pilot:** one warehouse catchment in Dubai/Abu Dhabi only after validating drive-time access, member density, rent and competitor pricing.
- **Assortment:** broad imported and local range; halal and culturally appropriate food categories; pack sizes and fresh mix matched to expatriate and Emirati household segments; strong convenience layer for customers with limited storage/transport.

### India

- **Mode:** do not choose JV or any alternative until counsel determines whether the exact model is MBRT, wholesale cash-and-carry or another classification and what restrictions apply. If MBRT, design a compliant structure within the 51% government-route cap and sourcing/backend requirements.
- **Preparation:** map qualifying suppliers and SME sourcing capacity, eligible city locations, local partner governance and capital commitments. No store commitment before the policy and commercial case are jointly viable.

### What must not change

Membership as the organising relationship; value pricing; limited and curated assortment; volume buying; high inventory turns; disciplined warehouse operations; quality and trust. Adaptation should improve relevance without turning Costco into a conventional supermarket with too many SKUs and too little scale leverage.

## 7. Quantitative model and sensitivity

Costco's 2023 global data are useful operating benchmarks, not direct forecasts for a new market: net sales US$237.71bn, merchandise gross margin 10.57%, SG&A 9.08% of sales, membership fee revenue US$4.58bn and worldwide renewal 90.4%. Costco itself states that the membership format materially influences profitability. These figures demonstrate the thin-margin, high-throughput requirement; they do not reveal a new-market store's rent, capex or ramp.

For market *j*:

- Annual sales = active paying members × visits per member/year × average basket.
- Membership revenue = paid memberships × local fee × realised collection/renewal factor.
- Merchandise gross profit = sales × local gross margin.
- Store contribution = merchandise gross profit + membership revenue + ancillary contribution − payroll − occupancy − utilities − freight/distribution − shrink − local taxes/compliance − allocated support.
- Break-even member count = (fixed store costs − non-member contribution) ÷ contribution per active member.
- Store NPV = discounted annual free cash flow less initial capex and working capital.

**Required inputs before investment:** catchment households by income; willingness-to-pay and membership conversion; annual trips; basket by category; local gross margin; import duty and freight; local sourcing; rent and build cost; labour; utilities; taxes; shrink; inventory turns; working capital; FX; ramp-up; cannibalisation; distribution-centre capex. Use low/base/high cases and sensitivities for member density, renewal, basket, gross margin, rent, freight and capex. Do not calculate NPV or payback until these are sourced.

## 8. Implementation roadmap and gates

**Phase 0 — 0–90 days: diligence**
- Owners: International Strategy, Finance, Legal/Tax, Real Estate, Merchandising, Supply Chain and HR.
- Brazil: legal/tax memo, metropolitan catchment analysis, competitor basket, site screen, supplier/distributor mapping, logistics simulation and membership concept test.
- UAE: licence/activity confirmation, site and rent screen, customer segmentation, local assortment test, import/logistics costs and competitor price basket.
- India: FDI classification opinion, partner/governance design, supplier eligibility and sourcing-capacity analysis.

**Gate 1:** no market advances without a clear legal route, a credible member-demand estimate, supplier coverage and site economics with a downside case.

**Phase 1 — months 4–9: design**
- Secure conditional site options; negotiate suppliers; recruit country leadership; design member acquisition and retention; validate food safety, labour, tax and data compliance; complete investment model.

**Gate 2:** approve one flagship only if expected returns exceed Costco's internal hurdle rate under a realistic downside case and the store can deliver the value proposition without margin or quality compromise.

**Phase 2 — months 10–24: launch and learn**
- Open one warehouse; weekly operational review during ramp; monthly investment committee dashboard; no second location until renewal, member economics and store contribution meet thresholds.

**Gate 3:** second store only after two consecutive review periods with acceptable member renewal trajectory, positive store-level contribution trajectory, inventory availability and food-safety/compliance performance.

## 9. Stakeholder, ethics and risk map

| Stakeholder | Main concern | Mitigation |
|---|---|---|
| Members | Genuine savings, quality, convenience and membership value | Transparent price comparisons, local range and service standards |
| Local suppliers/SMEs | Fair access, payment terms, quality requirements | Supplier development, transparent onboarding, timely payment |
| Employees | Safety, fair work, training and advancement | Local labour compliance, training and safe warehouse operations |
| Regulators | FDI, licensing, tax, food safety, competition and consumer protection | Local counsel, auditable compliance and early engagement |
| Communities | Traffic, waste, local business impacts | Site traffic plans, waste controls and local procurement |
| Investors | Capital discipline, FX and ramp-up risk | Staged capex, stop gates, downside scenarios and transparent reporting |

## 10. KPI dashboard

| KPI | Why it matters | Owner / cadence | Target method |
|---|---|---|---|
| Paid memberships and conversion | Demand validation | Country GM / weekly | Pilot funnel and break-even member density |
| Member acquisition cost | Economics of growth | Marketing / monthly | Below expected member lifetime contribution |
| Renewal and churn | Recurring value | Membership lead / monthly cohort | Converge toward internal mature-market hurdle, not assumed 90.4% immediately |
| Visits/member and basket | Sales productivity | Operations / weekly | Required to cover fixed costs in base/downside model |
| Gross margin and price index | Value promise | Merchandising / weekly | Competitive basket with acceptable contribution |
| Inventory turns and stockouts | Working capital and service | Supply chain / weekly | Category-specific operating targets |
| Local sourcing and supplier quality | Resilience and local fit | Procurement / monthly | Legal requirement where applicable and supplier scorecard |
| Labour productivity and safety | Cost and workforce quality | HR/Operations / monthly | Comparable productivity without safety trade-offs |
| Store contribution and ROIC | Capital discipline | Finance / monthly-quarterly | Hurdle rate and downside-case gates |

## 11. Six-slide storyboard

1. **Brazil first; UAE as fallback; India only after regulatory redesign** — decision and sequence.
2. **Costco wins only when membership density supports high-throughput economics** — business model and global baseline.
3. **Brazil offers scale and format adjacency, but tax and incumbency raise execution risk** — Brazil evidence.
4. **UAE is a smaller, higher-income, lower-friction learning market** — UAE evidence and limitations.
5. **India's market potential is real, but MBRT rules change ownership and sourcing economics** — policy evidence.
6. **One flagship, three gates, no automatic rollout** — implementation and investment controls.

## 12. Five likely judge questions

**Q1. Why Brazil before UAE when UAE is easier?**  
Because the potential scale and format adjacency may justify the additional complexity. The recommendation is conditional: if Brazil's tax/site/member-demand diligence fails, UAE becomes the first pilot. The scorecard is close enough that this is a genuine decision sensitivity.

**Q2. What makes Costco different from Assaí/Atacadão in Brazil?**  
It cannot rely on bulk and low price alone. It must prove a distinctive member proposition through quality, curated assortment, private label, imported/national brands, trust and service. If customers see no incremental value over local cash-and-carry, Costco should not enter.

**Q3. Why not India given its population?**  
Population is not addressable demand. The current MBRT policy creates a government approval route, ownership cap, backend infrastructure commitment, SME sourcing condition and eligible-city restrictions. Those affect governance and economics. India remains a monitored long-term option.

**Q4. How can you justify a pilot without NPV?**  
We cannot approve the final investment without NPV. The current recommendation is to fund diligence, not construction. NPV, payback and hurdle-rate analysis are Gate 2 requirements once site-level capex, rent, member demand and operating costs are known.

**Q5. What would make you reverse the sequence?**  
A validated UAE catchment with materially stronger member density, occupancy cost and expected returns than Brazil; or evidence that Brazil's tax/logistics burden or competitive pricing makes the Costco proposition uneconomic.

## 13. Assumption and evidence-gap register

| Item | Status | Decision impact / next evidence |
|---|---|---|
| Costco 2023 operating model and renewal | Fact, SEC filing | Global baseline only; not a local forecast |
| Brazil population/GDP and macro context | Fact, IMF/World Bank | National scale proxy; need city-level addressable demand |
| Brazil retail competitor scale | Fact, ABRAS ranking | Need local price baskets and format-level share |
| Brazil foreign investment openness | Fact, 2019 government guide | Current legal review required before commitment |
| Brazil indirect tax complexity | Fact, OECD 2023 | Model tax by SKU, state and supply route |
| UAE population/GDP/income | Fact, World Bank Spring 2024 | Need household segmentation and catchment data |
| UAE full foreign ownership | Fact with activity/licensing caveat | Confirm emirate, activity code and strategic-impact status |
| India MBRT policy conditions | Fact, DPIIT 2020 | Obtain counsel's opinion on Costco's exact operating format |
| Membership willingness-to-pay | Unknown | Local consumer research and paid pre-registration test |
| Store capex, rent, margin, payback | Unknown | Site-level commercial proposals and operating model |
| Final country ranking | Inference | Re-score after market-level evidence |

## 14. Internal red-team report and one revision

1. **High — Brazil-first is not yet proven.** Cash-and-carry adjacency is not the same as paid membership acceptance. Required fix: make member conversion and renewal explicit Gate 1/2 conditions; retain UAE as a live fallback.
2. **High — Brazil's competitive advantage may be weak.** Existing incumbents already compete on value and scale. Required fix: test a price basket and incremental value proposition; no entry if Costco cannot demonstrate member savings/quality advantage.
3. **High — India classification is unresolved.** Do not imply that a membership warehouse can bypass MBRT policy. Required fix: legal classification is a precondition; no store design around an assumed exemption.
4. **Medium — UAE market attractiveness relies too heavily on GDP per capita.** Required fix: use catchment household counts, expatriate churn, storage/transport patterns, rent and local competition; do not equate GDP per capita with household spend.
5. **Medium — no store economics can be calculated.** Required fix: the current ask is to fund diligence, not capex. A full investment memo must include NPV/IRR once inputs are sourced.
6. **Medium — source coverage is incomplete for customer behaviour and local competitor prices.** Required fix: primary research is necessary before final approval; public sources alone cannot validate willingness-to-pay.

**Revision applied:** Recommendation wording changed from a firm “Brazil launch first” to “Brazil first for full feasibility and investment process, with UAE as a genuine first-launch fallback.” All store openings remain conditional on legal clearance, validated membership demand and downside-case economics.
