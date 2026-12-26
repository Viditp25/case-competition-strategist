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
    D --> E["5. Check math & polish"]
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
- **Deck craft & PDF-first research:** Includes outline-only flow checks, an Eliminated Solutions 2×2 matrix (Quadrant Rule), Single-Slide Mode, PDF-first / initiating-coverage search hacks, and optional AI/visual tool guardrails (Elicit AI, NotebookLM, Napkin AI, Flourish, Flaticon).
- **Practice Casebooks & Guesstimate Directory:** Links 4 external prep folders (77 PDFs across Indian/global B-school casebooks + `RCS GUESSTIMATE BOOK.pdf`) and Unstop/D2C archives strictly for `PRACTICE` mode—never bundled or cited as live evidence.
- **Built for real competition rules:** Never advises breaking AI-use, research, or slide-limit rules.

---

## How to use it (pick your setup)

### Option A: Zero coding (ChatGPT, Claude, Gemini, DeepSeek)
1. Click the green **`<> Code`** button at the top of this page → **Download ZIP** and unzip it.
2. Upload **`SKILL.md`** (and any files in **`templates/`** or **`references/`** you need) into your AI chat along with your case brief.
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
git clone [https://github.com/Viditp25/case-competition-strategist.git](https://github.com/Viditp25/case-competition-strategist.git) ~/.agents/skills/case-competition-strategist

# Example for Claude Code (global)
git clone [https://github.com/Viditp25/case-competition-strategist.git](https://github.com/Viditp25/case-competition-strategist.git) ~/.claude/skills/case-competition-strategist

# Example for Google Antigravity (global)
git clone [https://github.com/Viditp25/case-competition-strategist.git](https://github.com/Viditp25/case-competition-strategist.git) ~/.gemini/config/skills/case-competition-strategist
```

---

## 4 copy-paste prompts

*(If you're in Claude Code or Antigravity, change `$case-competition-strategist` to `/case-competition-strategist`. If you're in normal web chat, say "Follow the attached SKILL.md".)*

**1. Solve a new case from scratch (`AUTO` mode)**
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
2. Build a clean fact/source ledger—start with free official data (`MOSPI`, `RBI`, `NITI Aayog`, `World Bank`, `IBEF`), use PDF-first / `"initiating coverage report"` searches, triangulate market sizes across 2 sources, and do not invent facts, surveys, or numbers.
3. Compare 3 realistic options (2 if binary), show eliminated options on an Impact vs. Feasibility 2×2 matrix (Quadrant Rule), recommend 1–2 practical Hero Solutions, and flag second-order risks if the plan succeeds.
4. Show all math clearly, verify the outline-only action-title flow, pick layouts from `references/slide-archetypes.md`, use `Source: <Publisher> (<domain>), accessed <Mon YYYY>` under every chart, close with `RRRN` (zero new facts), check the 30-second layman test, and give me likely judge Q&A questions (especially finance).
```

**2. Audit my existing draft or deck (`RED TEAM` mode)**
```text
Use $case-competition-strategist in RED TEAM mode with `references/red-team-rubric.md` on my draft [attach/path].

Run the 3-phase audit:
1. Check load-bearing pass/fail gates (including placeholders and copy-paste template residue).
2. Score the 7 quality dimensions (including the 20-point action-title + number check on 10 slides).
3. Give me only the top 3–5 highest-point-loss fixes with exact replacement wording—plus the 10 toughest questions judges will ask. Do not nitpick style or rewrite strong sections just to sound contrarian.
```

**3. Practice judge Q&A & drills (`PRACTICE` mode)**
```text
Use $case-competition-strategist in PRACTICE mode as a [Professor / Executive / Founder] judge.
Ask me tough questions about my deck [or pick a drill using `references/practice-casebooks.md`] one at a time. Only give feedback after I answer.
```

**4. Sharpen just one slide (`Single-Slide Mode`)**
```text
Use $case-competition-strategist in Single-Slide Mode on Slide [#] below [paste text or attach screenshot].
Skip the full-case report and give me:
1. A sharper quantified action title.
2. The best matching layout from `references/slide-archetypes.md` (max 4 visual zones — Quadrant Rule).
3. A 1-line bottom takeaway.
4. A clean `Source: <Publisher> (<domain>), accessed <Mon YYYY>` citation check.
```

---

## Honest limitations

- **No tool can guarantee a win.** Outcomes depend on your case data, judges, competitors, and how well you present.
- **Always follow your competition's rules.** If AI tools or external sources aren't allowed, don't use them.
- **Status:** All structural checks, tests, and helper scripts pass (`validate_package.py` + 13/13 unit tests). Controlled A/B/C benchmark runs against baseline AI outputs are currently **`NOT_RUN`** (in progress), and newer tips drawn from public winner accounts, deck corpora, and practice guides are explicitly marked as *Candidate* ideas rather than proven rules.

---

<details>
<summary><b>For developers & advanced users (folder map, scripts, tests)</b></summary>

### Folder structure
- `SKILL.md` — concise main entry point (80 lines) with live-case fast path
- `agents/openai.yaml` — Codex metadata and implicit invocation settings
- `scripts/` — zero-dependency Python helpers (stdlib only):
  - `init_case_workspace.py` — scaffolds a clean folder from `templates/`
  - `check_evidence_ledger.py` — flags missing sources, units, dates, duplicate IDs, or unverified rows
  - `reconcile_deliverable.py` — checks cited evidence IDs, word/slide limits, `TODO`/`TBD`/placeholders, `Source: <Publisher> (<domain>), accessed <Mon YYYY>` format, action-title + number scores, and `--forbidden-terms` copy-paste residue
  - `run_benchmark_batch.py` — creates isolated per-case benchmark prompt bundles (`--execute` runs Codex)
- `architecture/` — 5 modular components (`knowledge`, `reasoning`, `intelligence`, `execution`, `evaluation`)
- `references/` — domain playbooks (+ 6-domain audit matrix), 3-phase `red-team-rubric.md`, 15 `slide-archetypes.md`, `tools-and-data.md`, `practice-casebooks.md` (prep-only links), research synthesis, competitor notes, and source register
- `templates/` — `case-intake.md`, `evidence-ledger.md`, `judge-scorecard.md`, `presentation-storyboard.md`
- `benchmark/` — 10-case evaluation suite *(not loaded during live case solving)*

### Verify locally
```powershell
python validate_package.py
python tests\test_package.py
```

### Quick script examples
```powershell
python scripts\init_case_workspace.py .\my-case --name "My Case"
python scripts\check_evidence_ledger.py .\my-case\evidence-ledger.md
python scripts\reconcile_deliverable.py .\my-case\drafts\deck.md --ledger .\my-case\evidence-ledger.md --max-slides 5 --strict-polish --forbidden-terms "Tesla,GM"
```

</details>

---

Found a bug or want to share anonymized feedback? Open an issue or PR.  
Released under the [MIT License](LICENSE).
