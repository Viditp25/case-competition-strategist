# Case Competition Strategist — Portable Agent Skill

[https://img.shields.io/badge/version-0.11.0-blue]
[https://img.shields.io/badge/license-MIT-green]
[https://img.shields.io/badge/format-Agent%20Skills-purple]
[https://img.shields.io/badge/python-stdlib%20only-yellow]
[https://img.shields.io/badge/benchmark-NOT__RUN-lightgrey]

**Version:** `0.11.0`  
**Updated:** 23 December 2026  
**Format:** Open Agent Skills directory (`SKILL.md` + `agents/openai.yaml` + stdlib Python scripts)  
**License:** MIT

An open-source, modular Agent Skill built to help teams solve business case competitions with **rubric alignment, strict evidence tracking, unit-math sanity checks, second-order risk analysis, and Q&A readiness**—without fake precision or invented citations.

```mermaid
flowchart LR
    A["1. Lock Brief & Rules"] --> B["2. Evidence Ledger"]
    B --> C["3. Root-Cause Diagnosis"]
    C --> D["4. 3 Options -> 1-2 Hero Solutions"]
    D --> E["5. Reconcile & 30s Layman Check"]
    E --> F["6. Q&A Defense"]
```

> **Honest status note:** Structural validation, unit tests, and helper scripts pass (`validate_package.py` + `tests/test_package.py`). Controlled A/B/C benchmark runs (`benchmark/controlled_runs/CCB-01_p1_v010_replication/run_status.csv`) are currently **`NOT_RUN`**. Newly added winner-account patterns (`WP-13`–`WP-19`) remain explicitly labelled **`Candidate` (Evidence Level 3–4)** pending blind evaluation.

## Quick install (works across AI agents & IDEs)

Clone this repo into the folder your tool scans (make sure `SKILL.md` sits directly inside `case-competition-strategist/`):

| Tool | Project folder | Global folder | How to invoke |
| :--- | :--- | :--- | :--- |
| **OpenAI Codex** | `.agents/skills/case-competition-strategist/` | `~/.agents/skills/case-competition-strategist/` | `$case-competition-strategist` or `/skills` |
| **Google Antigravity** *(App, IDE, CLI)* | `.agents/skills/case-competition-strategist/` | `~/.gemini/config/skills/case-competition-strategist/` | `/case-competition-strategist` |
| **Claude Code** | `.claude/skills/case-competition-strategist/` | `~/.claude/skills/case-competition-strategist/` | `/case-competition-strategist` |
| **VS Code (GitHub Copilot)** | `.github/skills/` or `.agents/skills/` | `~/.copilot/skills/case-competition-strategist/` | Automatic when relevant |
| **Cursor** | `.agents/skills/` or `.cursor/skills/` | `~/.agents/skills/case-competition-strategist/` | Automatic or `/` in Agent chat |
| **DeepSeek / Web Chat LLMs** *(ChatGPT, Claude, Gemini)* | — | — | Attach `SKILL.md` + `templates/` and ask it to follow `AUTO` mode |

```bash
# Codex / Antigravity workspace / VS Code / Cursor (shared open path)
git clone [https://github.com/Viditp25/case-competition-strategist.git](https://github.com/Viditp25/case-competition-strategist.git) .agents/skills/case-competition-strategist

# Codex (global)
git clone [https://github.com/Viditp25/case-competition-strategist.git](https://github.com/Viditp25/case-competition-strategist.git) ~/.agents/skills/case-competition-strategist

# Claude Code (global)
git clone [https://github.com/Viditp25/case-competition-strategist.git](https://github.com/Viditp25/case-competition-strategist.git) ~/.claude/skills/case-competition-strategist

# Google Antigravity (global — App, IDE, and CLI)
git clone [https://github.com/Viditp25/case-competition-strategist.git](https://github.com/Viditp25/case-competition-strategist.git) ~/.gemini/config/skills/case-competition-strategist
```

Start a fresh session after installing so the tool detects `SKILL.md`.

## Copy-paste prompts

*(Swap `$case-competition-strategist` for `/case-competition-strategist` in Claude Code or Antigravity.)*

### 1. Solve a case end-to-end (`AUTO` mode)

```text
Use $case-competition-strategist in AUTO mode.

Competition / round: [name, round, deadline]
Required deliverable & limits: [e.g., 3-slide submission-only PDF / 5-slide deck / 1-page memo; appendix allowed?]
AI / external-research / sponsor-query rules: [paste exact rules]
Judge profile: [Academic / Industry CXO / Founder / Mixed / Unknown]
Launch-ceremony cues (if any): [any subtle priorities emphasized]
Case files: [attach or path to brief, exhibits, rubric]

Follow the live-case fast path (do not scan benchmark/).
1. Scaffold a workspace using scripts/init_case_workspace.py and lock the brief in case-intake.md (including hidden sub-problems and constraints).
2. Build evidence-ledger.md with exact locators and units, then run scripts/check_evidence_ledger.py. Do not invent facts, interviews, or numbers.
3. Diagnose root causes before choosing options. Compare 3 credible options (2 only if binary), narrow to 1–2 Day-1 implementable Hero Solutions (unless multi-vertical is required), and predict second-order problems created if the solution succeeds.
4. Build the financial/unit math transparently, draft the deliverable aligned to the rubric and judge profile, run scripts/reconcile_deliverable.py, and finish with the 30-second layman comprehension check + 6-point proofreading audit + Q&A bank with dedicated finance questions.
```

### 2. Audit an existing draft or deck (`RED TEAM` mode)

```text
Use $case-competition-strategist in RED TEAM mode on [draft/deck path] with rules/rubric at [path].
Do not rewrite from scratch—flag weak diagnosis, "plumbed" or unverified numbers, disconnected slides, second-order risks, and the 10 toughest judge Q&A traps.
```

### 3. Rehearse live judge Q&A (`PRACTICE` mode)

```text
Use $case-competition-strategist in PRACTICE mode as a [Professor / CXO / Founder] judge.
Grill me on [deck path] one question at a time (prioritizing unit math, feasibility, and why rejected options lost). Give feedback only after I finish answering.
```

## Example catch (why scripts + ledger matter)

Classic unit-math mistake found in public case-comp walkthroughs:
- **Claimed:** `10,000 customers × ₹400/month = ₹4 crore annual revenue`
- **Verified:** `10,000 × ₹400 = ₹40 lakh/month = ₹4.8 crore/year`

And when a draft references an unverified ID or blows past a slide limit, `reconcile_deliverable.py` flags it before you submit:

```text
Deliverable audit: ./my-case/drafts/deck.md
- Words: 420
- Detected slide/section headings: 6
- Unique evidence IDs cited: 4
ERROR: Detected 6 slides/sections, exceeding max limit 5.
ERROR: IDs cited in draft but missing from ledger: E-99
STATUS: FAIL (2 errors, 0 warnings)
```

## What's inside

| Path | Purpose |
| :--- | :--- |
| `SKILL.md` | Thin orchestrator (<130 lines), negative trigger exclusions, live-case fast path, and component boundaries |
| `agents/openai.yaml` | Codex-specific display metadata and implicit invocation policy |
| `scripts/` | Stdlib Python helpers: `init_case_workspace.py`, `check_evidence_ledger.py`, `reconcile_deliverable.py`, `run_benchmark_batch.py` |
| `architecture/` | Five modular components (`knowledge`, `reasoning`, `intelligence`, `execution`, `evaluation`) + decision-problem routing table |
| `references/` | Domain playbooks, research synthesis, competitor teardowns, and winner-research source register |
| `templates/` | Ready-to-fill `case-intake.md`, `evidence-ledger.md`, `judge-scorecard.md`, and `presentation-storyboard.md` |
| `benchmark/` | 10-case evaluation suite & A/B/C replication kit (*evaluation only — not loaded during live case runs*) |
| `validate_package.py` & `tests/` | Asset, frontmatter, JSON schema, link, and SHA-256 manifest validator + offline unit tests |

## Helper scripts

```bash
# 1. Scaffold a clean workspace for a new case
python3 scripts/init_case_workspace.py ./my-case --name "My Case"

# 2. Validate your evidence ledger (IDs, types, locators, dates, status)
python3 scripts/check_evidence_ledger.py ./my-case/evidence-ledger.md

# 3. Cross-check a draft against your evidence ledger and limits
python3 scripts/reconcile_deliverable.py ./my-case/drafts/deck.md --ledger ./my-case/evidence-ledger.md --max-slides 5

# 4. Run isolated benchmark prompt bundles (add --execute to run live Codex subprocesses)
python3 scripts/run_benchmark_batch.py
```

## Verify package integrity

```bash
python3 validate_package.py
python3 -B -m unittest tests/test_package.py
```

## Rules, limitations & AI-use compliance

- **Always follow each competition's actual rules** on AI usage, external research, sponsor contact, confidentiality, and slide/time limits. This skill never advises bypassing competition rules.
- **No guaranteed wins:** Outcomes depend on case data, judges, competitors, and team execution. This skill optimizes controllable factors: framing, evidence provenance, economics, implementation realism, and Q&A defense.
- **Survivorship bias warning:** Winner accounts in `references/winner-research-register.md` are self-reported or channel-featured anecdotes, explicitly separated from tested benchmark evidence.

## Contributing & roadmap

Found a failure mode, a broken rubric edge case, or want to share anonymized benchmark results from `run_benchmark_batch.py`? Open an issue or PR—see [`ROADMAP.md`](ROADMAP.md) for planned validation milestones.

Released under the [MIT License](LICENSE).
