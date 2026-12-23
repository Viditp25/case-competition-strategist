# Benchmark Source and Cutoff Audit — 16 December 2026

## Executive result

The ten-case dataset is useful for an exploratory evaluation, but its case inputs are not equally faithful. Three are based on full public student charges (P1), five on official organiser summaries (P2), and two are adapted challenges (P3). This provenance split must be retained in analysis.

Two HCGCC 2025 cutoffs were corrected from late-month placeholder dates to the official submission dates: CAVA 29 October 2025 and Boeing 23 November 2025. The HCGCC 2025 manual states the regional case was announced 21 October, due 29 October; the global case was announced 18 November, due 23 November, with live pitches 24–29 November. [Source](https://www.casecomp.org/competition-manual-2025).

## Case-by-case audit

| Case | Result | Action / caveat |
|---|---|---|
| CCB-01 Tesla | P1 confirmed | Public UW charge is available. Benchmark wording is a concise reformulation, not a verbatim case. Existing controlled run packet is reconstructed and should be marked pilot-only. |
| CCB-02 Costco | P1 listed | Public UW charge is linked. Preserve the 19 Apr 2024 cutoff encoded in the packet; verify the exact cover-date before using any ambiguous sources. |
| CCB-03 Starbucks China | P1 confirmed | The publicly indexed charge begins “April 12, 2025” and lists the three decision questions. [Source](https://foster.uw.edu/wp-content/uploads/2025/07/2025-Student-Charge-Long-Case-1.pdf). |
| CCB-04 Danone Russia | P2 confirmed | UW archive describes the stay/leave case, buyer-selection and asking-price questions. Danone's 14 Oct 2022 release records decision to initiate transfer of its Russia EDP business; do not conflate the 2023 external administration with contemporaneous evidence. [Archive](https://foster.uw.edu/centers/gbc/competitions/), [release](https://www.danone.com/newsroom/press-releases/danone-announces-it-plans-to-transfer-the-effective-control-of-its-edp-business-in-russia.html). |
| CCB-05 LEGO / BrickGPT | P2 confirmed | UW archive describes the 2025 RIICC challenge and BrickGPT's role in AI design of LEGO structures. Exact case-release date and full packet are not on the archive page; maintain imposed cutoff. [Source](https://foster.uw.edu/centers/gbc/competitions/). |
| CCB-06 Maersk | P2 confirmed | UW archive says the 2024 RIICC asked teams to revisit Maersk's 2016 vertical-integration strategy and assess global supply-chain changes, KPIs and financial metrics. [Source](https://foster.uw.edu/centers/gbc/competitions/). |
| CCB-07 CAVA | P2 confirmed; cutoff corrected | HCGCC 2025 manual records regional release 21 Oct and submission deadline 29 Oct. The public regional-case page is an 18-image gallery; the text packet is a reconstruction of the official summary, not a full transcribed case. [Manual](https://www.casecomp.org/competition-manual-2025), [gallery](https://www.casecomp.org/regional-case-2025). |
| CCB-08 Boeing | P2 confirmed; cutoff corrected | HCGCC 2025 manual records global release 18 Nov and submission deadline 23 Nov, with live pitches through 29 Nov. The public challenge summary and winning submissions are not the same as the missing full case packet. [Manual](https://www.casecomp.org/competition-manual-2025), [solutions](https://www.casecomp.org/top-case-solutions-2025). |
| CCB-09 Great Salt Lake | P3 confirmed | This is an adapted exercise around the KMS-SI challenge theme and a public winning prospectus, not the original prompt. Exact official weights are public (25/25/25/20/5). Keep winning material out of candidate runs. [Criteria](https://www.sustainableinvestingchallenge.org/deliverables-and-judging-criteria). |
| CCB-10 Haiti maternal health | P3 confirmed | Notre Dame confirms the 2026 topic, release 13 Oct and competition day 31 Oct; it states requirements and criteria vary by year. Packet is an adapted research challenge, not the released brief. National maternal mortality data must not be used as a Central Plateau baseline. [Source](https://globalhealth.nd.edu/education/student-opportunities/global-health-case-competition/). |

## HCGCC criteria handling

HCGCC 2025 publicly lists regional and global judging criterion names and deck/timing instructions, but says detailed rubric material is given to registered participants/finalists. The benchmark therefore uses the common rubric and case overlays without inventing official HCGCC weights. Do not silently substitute the current 2026 manual for 2025 event requirements. [2025 manual](https://www.casecomp.org/competition-manual-2025).

## Cohort reporting

- **P1:** 3 cases — strongest available historical prompt evidence.
- **P2:** 5 cases — valid challenge themes, but incomplete original case inputs; report separately.
- **P3:** 2 cases — adapted, useful for stress testing transfer to impact finance and public health, not for claims about performance on original competition cases.

## Remaining research limitations

1. The Costco official PDF should be checked visually for the exact charge cover-date before finalising any strict date claim.
2. CCB-05 and CCB-06 archive summaries do not provide exact case release/deadline dates; their cutoffs remain imposed, not historical competition timestamps.
3. CCB-07's 18-page gallery and CCB-08's public winner deck are not model inputs. A future release may transcribe only the official prompt and exhibits under acceptable terms; no winning response should enter candidate inputs.
4. The original Notre Dame 2026 case packet and detailed rubric are unavailable in the public topic page. Do not infer its local clinical facts from national data.

## Score comparability note

The earlier Tesla pilot and controlled-run scorecards were drafted before the v0.2 common rubric was standardised. Their scores (including the previously reported 53/74/87) are not comparable to future v0.8 benchmark results and must not be included in the A/B/C dataset.
