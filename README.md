# Case Competition Strategist

<p>
  <img alt="Version" src="https://img.shields.io/badge/version-0.16.0-blue">
  <img alt="License" src="https://img.shields.io/badge/license-MIT-green">
  <img alt="Works With" src="https://img.shields.io/badge/works%20with-Codex%20%7C%20Claude%20%7C%20Antigravity%20%7C%20VS%20Code-purple">
</p>

**A free, open-source AI playbook for solving business case competitions properly.**

Instead of giving you generic ChatGPT answers with made-up market sizes and shaky math, it guides your AI step-by-step like a disciplined strategy partner: read the rules first, track every fact and source, double-check the math, anticipate follow-up risks, and prepare you for tough judge Q&A.

```mermaid
flowchart LR
    A["1. Understand the rules"] --> B["2. Fact & source tracker"]
    B --> C["3. Find the real problem"]
    C --> D["4. Pick 1–2 strong solutions"]
    D --> E["5. Check math & clarity"]
    E --> F["6. Prep for judge Q&A"]
```

---

## Why use this instead of a normal prompt?

- **No fake numbers:** Every fact, estimate, and assumption is separated and tracked—never invented.
- **Official data first & triangulation:** Starts India cases with free primary sources (`MOSPI`, `RBI`, `NITI Aayog`, `World Bank`, `IBEF`), flags unopened paywalled charts, and asks for 2 sources on headline market sizes.
- **Catches real mistakes:** For example, people often write `10,000 customers × ₹400/month = ₹4 Cr/year` (it's actually **`₹40 lakh/month = ₹4.8 Cr/year`**). This playbook checks unit math before you submit.
- **Thinks past Round 1:** Asks *"If our solution succeeds, what new problem does it create?"* and checks whether a non-MBA judge can understand your main idea in **30 seconds**.
- **Automated polish & rubric scanner:** `scripts/reconcile_deliverable.py` checks evidence IDs, `TODO`/`TBD`/placeholder text, `Source: <Publisher> (<domain>), accessed <Mon YYYY>` citations, action-title + number scores, and copy-paste residue.
- **3-phase Red-Team rubric & 15 slide blueprints:** Audits decks on pass/fail gates, 7 scored dimensions (including a 20-point action-title + number check), and top 3–5 fixes—plus a 15-layout quick-picker and a 6-domain audit matrix (Marketing, M&A, Ops, Policy, Social Impact, Strategy).
- **Deck craft & PDF-first research:** Includes outline-only flow checks, an Eliminated Solutions 2×2 matrix (Quadrant Rule), Single-Slide Mode, PDF-first / initiating-coverage search hacks, and optional AI/visual tool guardrails (Elicit, NotebookLM, Napkin AI, Flourish, Flaticon).
- **Practice Casebooks & Guesstimate Directory:** Links 4 external prep folders (77 PDFs across Indian/global B-school casebooks + `RCS GUESSTIMATE BOOK.pdf`) and Unstop/D2C archives strictly for `PRACTICE` mode—never bundled or cited as live evidence.
- **Built for real competition rules:** Never advises breaking AI-use, research, or slide-limit rules.

---

## How to use it (pick your setup)

### Option A: Zero coding (ChatGPT, Claude, Gemini, DeepSeek)
1. Click the green **`<> Code`** button at the top of this page → **Download ZIP** and unzip it.
2. Upload **`SKILL.md`** (and any files in **`templates/`**) into your AI chat along with your case brief.
3. Paste one of the prompts below.

### Option B: AI coding apps & agents (one-time setup)
Copy this repo into the folder your tool reads from (start a fresh chat afterward):

| App | Where to install | Command to run |
| :--- | :--- | :--- |
| **OpenAI Codex** | `~/.agents/skills/case-competition-strategist` | `$case-competition-strategist` |
| **Google Antigravity** *(App, IDE, CLI)* | `~/.gemini/config/skills/case-competition-strategist` | `/case-competition-strategist` |
| **Claude Code** | `~/.claude/skills/case-competition-strategist` | `/case-competition-strategist` |
| **VS Code (Copilot) / Cursor** | `.agents/skills/case-competition-strategist` *(inside your project)* | Auto-detects when relevant |

```bash
# Example for OpenAI Codex (global)
git clone https://github.com/Viditp25/case-competition-strategist.git ~/.agents/skills/case-competition-strategist

# Example for Claude Code (global)
git clone https://github.com/Viditp25/case-competition-strategist.git ~/.claude/skills/case-competition-strategist

# Example for Google Antigravity (global)
git clone https://github.com/Viditp25/case-competition-strategist.git ~/.gemini/config/skills/case-competition-strategist
```

---

## 3 copy-paste prompts

*(If you're in Claude Code or Antigravity, change `$case-competition-strategist` to `/case-competition-strategist`. If you're in normal web chat, say "Follow the attached SKILL.md".)*

**1. Solve a new case from scratch**
```text
Use $case-competition-strategist in AUTO mode.

Competition & deadline: [name, round, deadline]
Format & limits: [e.g., 3-slide PDF / 5-slide deck / 1-page memo]
Rules (AI, research, sponsor contact): [paste exact rules]
Who is judging: [Professors / Company Executives / Founders / Mixed / Unknown]
Any hints from the launch call: [optional]
Files: [attach brief, data, rubric]

Help me:
1. Lock the rules, hidden constraints, and real question being asked.
2. Build a clean fact/source ledger—start with free official data, triangulate market sizes across 2 sources, and do not invent facts, surveys, or numbers.
3. Compare 3 realistic options (2 if binary), recommend 1–2 practical Hero Solutions, and flag second-order risks if the plan succeeds.
4. Show all math clearly, build the storyline/deck plan with `Source: <Publisher>, <Year>` under every chart, check the 30-second layman test, and give me likely judge Q&A questions (especially finance).
```

**2. Check my existing draft or deck for flaws**
```text
Use $case-competition-strategist in RED TEAM mode on my draft [attach/path].
Don't rewrite everything—just catch weak logic, shaky/unverified numbers, disconnected slides, hidden risks, and the 10 toughest questions judges will ask.
```

**3. Practice judge Q&A**
```text
Use $case-competition-strategist in PRACTICE mode as a [Professor / Executive / Founder] judge.
Ask me tough questions about my deck one at a time. Only give feedback after I answer.
```

---

## Honest limitations

- **No tool can guarantee a win.** Outcomes depend on your case data, judges, competitors, and how well you present.
- **Always follow your competition's rules.** If AI tools or external sources aren't allowed, don't use them.
- **Status:** All structural checks, tests, and helper scripts pass. Controlled A/B/C benchmark runs against baseline AI outputs are currently **`NOT_RUN`** (in progress), and newer tips drawn from public winner accounts are explicitly marked as *Candidate* ideas rather than proven rules.

---

<details>
<summary><b>For developers & advanced users (folder map, scripts, tests)</b></summary>

### Folder structure
- `SKILL.md` — concise main entry point (<130 lines) with live-case fast path
- `agents/openai.yaml` — Codex metadata and implicit invocation settings
- `scripts/` — zero-dependency Python helpers (stdlib only):
  - `init_case_workspace.py` — scaffolds a clean folder from `templates/`
  - `check_evidence_ledger.py` — flags missing sources, units, dates, duplicate IDs, or unverified rows
  - `reconcile_deliverable.py` — checks cited evidence IDs, word/slide limits, and figures in a draft
  - `run_benchmark_batch.py` — creates isolated per-case benchmark prompt bundles (`--execute` runs Codex)
- `architecture/` — 5 modular components (`knowledge`, `reasoning`, `intelligence`, `execution`, `evaluation`)
- `references/` — domain playbooks, official free starter sources, research synthesis, competitor notes, and source register
- `templates/` — `case-intake.md`, `evidence-ledger.md`, `judge-scorecard.md`, `presentation-storyboard.md`
- `benchmark/` — 10-case evaluation suite *(not loaded during live case solving)*

### Verify locally
```bash
python3 validate_package.py
python3 -B -m unittest tests/test_package.py
```

### Quick script examples
```bash
python3 scripts/init_case_workspace.py ./my-case --name "My Case"
python3 scripts/check_evidence_ledger.py ./my-case/evidence-ledger.md
python3 scripts/reconcile_deliverable.py ./my-case/drafts/deck.md --ledger ./my-case/evidence-ledger.md --max-slides 5
```

</details>

---

Found a bug or want to share anonymized feedback? Open an issue or PR.  
Released under the [MIT License](LICENSE).
