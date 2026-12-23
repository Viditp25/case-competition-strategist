# Case Competition Strategist — Portable Agent Skill

**Version:** `0.11.0`  
**Updated:** 22 December 2026  
**Format:** Open Agent Skills directory (`SKILL.md` + `agents/openai.yaml` + stdlib Python scripts)  
**License:** MIT

An open-source, modular Agent Skill built to help teams solve business case competitions with **rubric alignment, strict evidence tracking, unit-math sanity checks, second-order risk analysis, and Q&A readiness**—without fake precision or invented citations.

> **Honest status note:** Structural validation, unit tests, and helper scripts pass (`validate_package.py` + `tests/test_package.py`). Controlled A/B/C benchmark runs (`benchmark/controlled_runs/CCB-01_p1_v010_replication/run_status.csv`) are currently **`NOT_RUN`**. Newly added winner-account patterns (`WP-13`–`WP-19`) remain explicitly labelled **`Candidate` (Evidence Level 3–4)** pending blind evaluation.

## Quick install (OpenAI Codex)

Clone directly into your Codex skills directory (make sure `SKILL.md` sits directly inside `case-competition-strategist/`):

```bash
# Personal (all projects)
git clone [https://github.com/Viditp25/case-competition-strategist.git](https://github.com/Viditp25/case-competition-strategist.git) ~/.agents/skills/case-competition-strategist
```

Start a fresh Codex session, run `/skills` to verify it appears, and invoke it with:

```text
Use $case-competition-strategist in AUTO mode.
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
