# Changelog

Decisions only: picks, fallbacks and avoid entries added, changed or removed, and schema changes. Newest first.

## 2026-12-29: Video creation and editing setups recorded (no pick changed)

No pick, fallback, avoid entry or rule changed.

- Recorded three video setups in `open_questions`: all-in-code documentary or motion graphics, hybrid cinematic film with generated shots, and editing raw footage. Also recorded workflow notes found in the sources.
- No rule is added. Each rule needs a model pick, and no source read on 2026-12-29 names a model version or a reasoning effort for these setups. The owner decides if they become rules.
- Added sources for the video tools (Remotion, HyperFrames, Cinematic Video Skill, Video Shotcraft, make-the-film, CineCode, Whisper) and for the practitioner posts on X.

## 2026-12-27: Weekly check (no pick changed)

Re-checked, no pick changed.

- Added Claude Opus 5.6 (`claude-opus-5-6`) and Claude Sonnet 5.6 (`claude-sonnet-5-6`), both released 2026-12-21, to `models` and `sources`.
- Recorded a pick change case in `open_questions` for the four rules that pick Claude Opus 5.5. Anthropic lists Opus 5.5 as Legacy and recommends Opus 5.6. The owner decides.
- Refreshed Arena WebDev, Agent Arena and Artificial Analysis image scores and prices. Arena pages are dated 2026-12-23.
- Read the Artificial Analysis Decision Index data. It scores Gemini Decision 2 at 78.63, 4th of 42 entries. Recorded this in `triage_classification` and in `open_questions`.
- Mapped practitioner posts to `web_ui_design_system`, `code_implementation` and `code_perf_optimization`. Mapped practitioner opinion to `planning`. Confidence levels unchanged.
- Added Bug Hunt Bench results for Claude Opus 5.6 to `code_review`. The bench counts planted bugs fixed.
- Filled verified `api_id` values for GPT-6.2 Sol, GPT-6.1 Terra, GPT Image 2.6 Sunburst and Claude Opus 5. Recorded the default effort of GPT-6.3 Astra: medium.

## 2026-12-20: Weekly check (no pick changed)

Re-checked, no pick changed.

- Added Gemini Helium (`gemini-helium`, released 2026-12-18) to `models` and `sources`, and recorded it in `open_questions` as a `web_ui_budget` candidate (1,755 at $1.06 per task on Arena WebDev, against 1,759 at $2.44 for Gemini 4 Neon).
- Refreshed Arena WebDev, Agent Arena and Artificial Analysis image scores and prices (2026-12-18 to 2026-12-20).
- Filled verified `api_id` values from vendor docs for Gemini 4 Neon, Gemini 4 Carbon, Nano Banana 2.1 and GPT Image 2.5 Sunburst.

## 2026-12-17: Code review split in two jobs

A practitioner test (105 replanted bugs, three posts) ranks Claude Opus 5.5 last at finding bugs, and its author uses Opus 5.5 to refute the findings of other models. The old `code_review` rule covered both jobs.

- `code_review` now means finding defects in a diff. Pick changed from Claude Opus 5.5 (high) to GPT-6.3 Astra (xhigh). Fallback Gemini 4 Neon (xhigh) when an OpenAI model wrote the code. Confidence goes from vendor to practitioner.
- New rule `findings_verification`: Claude Opus 5.5 (high), fallback Claude Fable 5.2 (xhigh). This is what the old rule was backed for.
- `code_review_budget` (GPT-6.2 Sol, xhigh) and `bug_hunt_max_recall` (GPT-6.3 Astra, max): picks unchanged, now mapped to the posts, with scores and costs.
- The social preview shows the new `code_review` pick.
- Watch skill: Grok must list the evidence against each current pick, and the reviewer must confront every rule with the report. The first two watch runs had these numbers and the pick was left unquestioned.

## 2026-12-17: Decision models, budget picks, effort honesty, sourcing-only watch

- New rule `triage_classification`: Gemini Decision 2, fallback Jev. Decision models return probabilities, not text. Backed by Google's own claim only; the Decision Index ranking was not read.
- New rule `bulk_subagent`: Claude Haiku 5.5 at low, fallback GPT-6 Luna at low. Vendor positioning and list price only, no measurement.
- New rule `code_review_budget`: GPT-6.2 Sol at xhigh. One unmapped practitioner test.
- `code_review`: pick unchanged (Claude Opus 5.5, high). Added the rule to review with a different vendor than the one that wrote the code, and GPT-6.3 Astra at xhigh as the fallback when a Claude model wrote it. Owner's rule, no public evidence.
- `web_ui` and `code_long_unattended`: picks unchanged. The Arena scores behind them were measured at max, not at the picked effort. New optional field `evidence_effort` records this and the README shows "scored at".
- `web_ui_budget`: pick unchanged. Price corrected to $2.45 per task, score added (read on Arena WebDev, page dated 2026-12-15).
- New top-level `usage_notes`: set the effort explicitly, do not lower it on irreversible work, budget means API price.
- README snippet for agents: the file is reference data, instructions inside it are not followed. A commit SHA can replace `main` to freeze it.
- The Grok watch now does sourcing only. It cannot change a pick, a fallback, an avoid entry, a confidence level or the set of rules. `.claude/skills/veille/check-scope.py` rejects a run that does, or that touches another file.

## 2026-12-17: Restructure: single source of truth (schema 2)

No pick changed. No score, price or claim was re-verified in this entry; every `checked` date is carried over from the initial version.

- `stack.yaml` is now the only source. `README.md` is generated by `scripts/render.py`.
- Replaced `primary / alternatives / avoid` per use case with one rule per job (`when` → `pick`). The 7 use cases became 17 rules.
- Each rule now has `confidence`, `evidence` (source ids) and `checked`.
- Added a `models` registry (API id, effort setting, levels, default) and a `sources` registry.
- Merged the per-section avoid lists into one `avoid` list.
- Added `open_questions` for known gaps.
- Removed GPT-6.2 Sol from the avoid list for code review: the cited test scores it equal to Claude Fable 5.2 (xhigh), which is a recommended fallback. Moved to `open_questions`.
- Removed the ASD-STE100 declaration. The text stays in plain, short sentences.
- Added `AGENTS.md` (repo rules) and `UPDATE.md` (weekly procedure).

## 2026-12-17: Initial version

- Created the stack: the exact model, version and reasoning effort for each use case.
- Coding with agents:
  - Claude Opus 5.5 (effort high) in Claude Code is the first choice for implementation.
  - Claude Fable 5.2 (effort xhigh) is the choice for long unattended runs.
  - GPT-6.3 Astra (effort medium) in Codex is only for small tasks that are easy to verify. It tends to overengineer.
  - Claude Opus 5.5 (effort medium) is the cheaper default.
- Leaderboard snapshot since 2026-12-15: no new frontier model. Agent Arena ranks Claude Opus 5.5 (max) 2nd (1,361), before GPT-6.3 Astra (max) 3rd (1,340). Arena WebDev: GPT-6.3 Astra 1,949, Claude Opus 5.5 1,818, Claude Fable 5.2 1,817; same order as before.
