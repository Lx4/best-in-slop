<!-- GENERATED from stack.yaml by scripts/render.py. Do not edit by hand. -->

<p align="center"><img src="assets/banner.svg" alt="Best in Slop: the right model, exact version and effort for each job" width="100%"></p>

# Best in Slop

**Which AI model, which exact version, which effort, for which job.** One table, re-checked every week. Every pick says what backs it: a benchmark, a vendor claim, or just a post on X.

Best in Slot, for your AI gear.

**Last updated: 2026-12-17** · [`stack.yaml`](stack.yaml) is the source of truth · [changelog](CHANGELOG.md) · ![check](https://github.com/Lx4/best-in-slop/actions/workflows/check.yml/badge.svg)

One opinionated stack: the best pick for each job, with a budget pick where one exists. Each pick is an exact model, version and reasoning effort, because sibling versions (for example GPT-6.2 Astra and GPT-6.3 Astra) perform very differently.

## Decision table

Find your job in the `When` column and use that row.

| When | Use | Effort | In | Backed by |
| --- | --- | --- | --- | --- |
| New site, UI or artifact with no existing design system to follow. | **GPT-6.3 Astra** | `high` | Codex / ChatGPT | benchmark |
| The result must follow an existing design system. | **Claude Opus 5.5** | `high` | Claude Code | practitioner |
| Web or UI work where cost per task matters. | **Gemini 4 Neon** | thinking `xhigh` | API / Gemini app | benchmark |
| Implementing a feature or change, with you in the loop. | **Claude Opus 5.5** | `high` | Claude Code | practitioner |
| Long agent run with nobody watching. | **Claude Fable 5.2** | `xhigh` | Claude Code | benchmark |
| Small task whose result is easy to verify. | **GPT-6.3 Astra** | `medium` | Codex | benchmark |
| Everyday coding where cost matters. | **Claude Opus 5.5** | `medium` | Claude Code | vendor |
| Performance optimization of existing code. | **Gemini 4 Neon** | thinking `high` | API / Gemini app | practitioner |
| Planning, architecture, breaking work down before any code. | **Claude Fable 5.2** | `high` | Claude Code | none |
| Reviewing a diff, or triaging findings from another model. | **Claude Opus 5.5** | `high` | Claude Code | vendor |
| You want the maximum number of bugs found and accept noise. | **GPT-6.3 Astra** | `max` | Codex | practitioner |
| Best image quality. | **GPT Image 2.6 Sunburst** | complexity `high` | API / ChatGPT | benchmark |
| Good image quality at about one sixth of the price. | **Nano Banana 3** | thinking `high` | API / Gemini app | benchmark |
| Cheapest acceptable images, high volume. | **FLUX 3.1 Image (Fast)** | n/a | API | vendor |
| Understanding video or audio input. | **GPT-6.3 Astra** | `medium` | ChatGPT / Codex | vendor |
| Creating or editing videos and animations. | **GPT-6.3 Astra** | `high` | Codex | vendor |
| Driving a desktop in real time. | **GPT-6.1 Terra** | `medium` | ChatGPT desktop (Skydive) | press |

**Backed by** is the strongest evidence for the pick:

- `benchmark`: Public leaderboard or reproducible test.
- `vendor`: Vendor documentation or vendor claim.
- `press`: Third-party article.
- `practitioner`: Isolated practitioner posts on X. Not a benchmark.
- `none`: No evidence recorded yet. Treat as a guess.

## Give it to your agent

Add this line to your `CLAUDE.md`, `AGENTS.md` or system prompt:

> Before you choose a model or a reasoning effort for a task, read https://raw.githubusercontent.com/Lx4/best-in-slop/main/stack.yaml and follow the rule whose `when` matches the task.

## Disagree?

Good. [Open an issue](https://github.com/Lx4/best-in-slop/issues/new) with a link. A benchmark beats a vendor claim, and a vendor claim beats a post. Picks change when the evidence does.

## Avoid

| Model | For | Why | Backed by |
| --- | --- | --- | --- |
| GPT-6.2 Astra | everything | Lower scores than GPT-6.3 Astra on Arena WebDev (1,776, 4th) and Agent Arena. No native audio or video, no Persistent mode. | benchmark |
| Claude Opus 5 | everything | Opus 5 and older Opus are less capable and more expensive than Opus 5.5. | vendor |
| GPT-6.3 Astra | `code_long_unattended` | It often needs supervision. Also reported as a poor personal assistant. | practitioner |
| GPT Image 2.5 Sunburst | `image_best`, `image_mid`, `image_budget` | Replaced by GPT Image 2.6 Sunburst. | vendor |
| Nano Banana 2.1 | `image_best`, `image_mid`, `image_budget` | Replaced by Nano Banana 3. | vendor |

## Details

### Web, UI, artifacts

**`web_ui`**: New site, UI or artifact with no existing design system to follow.

- Pick: GPT-6.3 Astra, `high`, in Codex / ChatGPT
- Why: #1 on Arena WebDev (1,949). OpenAI reports that reviewers preferred its sites to GPT-6.2 Astra in nearly 4 of 5 comparisons.
- Backed by: benchmark · evidence: [arena-webdev](https://arena.ai/leaderboard/code/webdev), [openai-astra-63-intro](https://openai.com/index/introducing-gpt-6-3-astra) · checked 2026-12-17

**`web_ui_design_system`**: The result must follow an existing design system.

- Pick: Claude Opus 5.5, `high`, in Claude Code
- Fallback: Claude Fable 5.2, `high`, in Claude Code.
- Why: Practitioners report that GPT-6.3 Astra does not follow an existing design system.
- Backed by: practitioner · evidence: none mapped · checked 2026-12-17

**`web_ui_budget`**: Web or UI work where cost per task matters.

- Pick: Gemini 4 Neon, thinking `xhigh`, in API / Gemini app
- Why: $2.44 per task on Arena WebDev.
- Backed by: benchmark · evidence: [arena-webdev](https://arena.ai/leaderboard/code/webdev) · checked 2026-12-17

### Coding with agents

**`code_implementation`**: Implementing a feature or change, with you in the loop.

- Pick: Claude Opus 5.5, `high`, in Claude Code
- Why: Strong implementation model. It avoids the overengineering that practitioners report for GPT-6.3 Astra when it writes code (also seen in practitioner bug audits).
- Backed by: practitioner · evidence: none mapped · checked 2026-12-17

**`code_long_unattended`**: Long agent run with nobody watching.

- Pick: Claude Fable 5.2, `xhigh`, in Claude Code
- Why: #1 on Agent Arena (1,433).
- How: Claude Code sets Fable 5.2 to medium by default. Enter `/model fable`, then `/effort xhigh`.
- Backed by: benchmark · evidence: [arena-agent](https://arena.ai/leaderboard/agent), [claude-code-model-config](https://code.claude.com/docs/en/model-config) · checked 2026-12-17

**`code_small_verifiable`**: Small task whose result is easy to verify.

- Pick: GPT-6.3 Astra, `medium`, in Codex
- Why: Fast and cheap: 1,270 on Agent Arena at $0.80 per task.
- How: It tends to overengineer. Keep the scope small and review the diff.
- Backed by: benchmark · evidence: [arena-agent](https://arena.ai/leaderboard/agent) · checked 2026-12-17

**`code_default_budget`**: Everyday coding where cost matters.

- Pick: Claude Opus 5.5, `medium`, in Claude Code
- Why: This is the Claude Code default. Anthropic reports that Opus 5.5 at medium equals or exceeds Opus 5 at high on coding.
- Backed by: vendor · evidence: [anthropic-opus-55](https://platform.claude.com/docs/en/models/opus-5-5/overview), [claude-code-model-config](https://code.claude.com/docs/en/model-config) · checked 2026-12-17

**`code_perf_optimization`**: Performance optimization of existing code.

- Pick: Gemini 4 Neon, thinking `high`, in API / Gemini app
- Why: Practitioner reports only. `high` is the default thinking level.
- Backed by: practitioner · evidence: none mapped · checked 2026-12-17

### Planning and review

**`planning`**: Planning, architecture, breaking work down before any code.

- Pick: Claude Fable 5.2, `high`, in Claude Code
- Fallback: Claude Opus 5.5, `high`, in Claude Code. For example to orchestrate GPT-6.3 Astra workers (practitioner opinion).
- Why: No evidence recorded.
- Backed by: none · evidence: none mapped · checked 2026-12-17

**`code_review`**: Reviewing a diff, or triaging findings from another model.

- Pick: Claude Opus 5.5, `high`, in Claude Code
- Fallback: Claude Fable 5.2, `xhigh`, in Claude Code. For delicate changes.
- Why: Claude Code recommends high when verification is important or edge cases are probable. In a practitioner test with 105 bugs, practitioners trusted Opus 5.5 to triage the findings.
- How: Since Claude Code 2.1.348, `/code-review` on Opus 5.5 and Fable below max effort hides minor findings. Add `--include-nits` to show them.
- Backed by: vendor · evidence: [claude-code-model-config](https://code.claude.com/docs/en/model-config), [claude-code-changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md) · checked 2026-12-17

**`bug_hunt_max_recall`**: You want the maximum number of bugs found and accept noise.

- Pick: GPT-6.3 Astra, `max`, in Codex
- Why: In a practitioner test with 105 bugs, it found the most bugs, but many of its additional findings were noise.
- How: Use it only when Claude Opus 5.5 triages the results (see code_review).
- Backed by: practitioner · evidence: none mapped · checked 2026-12-17

### Images

**`image_best`**: Best image quality.

- Pick: GPT Image 2.6 Sunburst, complexity `high`, in API / ChatGPT
- Why: #1 on the Artificial Analysis image leaderboard (Elo 1,264). About $211 per 1k images. `high` is the default complexity.
- Backed by: benchmark · evidence: [aa-image](https://artificialanalysis.ai/image/leaderboard/text-to-image), [openai-image-guide](https://developers.openai.com/api/docs/guides/image-generation) · checked 2026-12-17

**`image_mid`**: Good image quality at about one sixth of the price.

- Pick: Nano Banana 3, thinking `high`, in API / Gemini app
- Why: Elo 1,212, about $34 per 1k images.
- Backed by: benchmark · evidence: [aa-image](https://artificialanalysis.ai/image/leaderboard/text-to-image), [google-nano-banana-3](https://aistudio.google.com/docs/models/gemini-nano-banana-3) · checked 2026-12-17

**`image_budget`**: Cheapest acceptable images, high volume.

- Pick: FLUX 3.1 Image (Fast), in API
- Why: $15 per 1k images.
- Backed by: vendor · evidence: [bfl-flux-31](https://bfl.ai/blog/flux-3-1) · checked 2026-12-17

### Video, audio, computer use

**`video_audio_understanding`**: Understanding video or audio input.

- Pick: GPT-6.3 Astra, `medium`, in ChatGPT / Codex
- Why: It has native audio input and video understanding.
- Backed by: vendor · evidence: [openai-astra-63-model](https://developers.openai.com/api/docs/models/gpt-6.3-astra) · checked 2026-12-17

**`video_editing`**: Creating or editing videos and animations.

- Pick: GPT-6.3 Astra, `high`, in Codex
- Why: OpenAI states: "substantially better at creating and editing videos and animations". The claim that Fable is better for editing is practitioner opinion, and the reports are mixed.
- Backed by: vendor · evidence: [openai-astra-63-intro](https://openai.com/index/introducing-gpt-6-3-astra) · checked 2026-12-17

**`computer_use`**: Driving a desktop in real time.

- Pick: GPT-6.1 Terra, `medium`, in ChatGPT desktop (Skydive)
- Why: It powers Skydive, the real-time computer use feature from OpenAI. `medium` is the default. Availability differs by plan and region. No comparison with other vendors recorded.
- Backed by: press · evidence: [ppc-skydive](https://ppc.land/openais-skydive-lets-chatgpt-drive-a-mac-but-pro-users-in-europe-wait/) · checked 2026-12-17

## Effort levels per model

| Model | API id | Setting | Levels | Default |
| --- | --- | --- | --- | --- |
| Claude Fable 5.2 | `claude-fable-5-2` | effort | low, medium, high, xhigh, max. | high (API); medium (Claude Code) |
| Claude Opus 5.5 | `claude-opus-5-5` | effort | low, medium, high, xhigh, max. | medium |
| GPT-6.3 Astra | `gpt-6.3-astra` | effort | low, medium, high, xhigh, max. Also has a Persistent mode. | ? |
| GPT-6.2 Sol | ? | effort | low, medium, high, xhigh, max. Rejects effort `none`. | ? |
| GPT-6.1 Terra | ? | effort | none, low, medium, high, xhigh, max. | medium |
| Gemini 4 Neon | ? | thinking | low, medium, high, xhigh. | high |
| Gemini 4 Carbon | ? | thinking | low, medium, high. | medium |
| GPT Image 2.6 Sunburst | ? | complexity | low, medium, high. | high |
| Nano Banana 3 | `gemini-nano-banana-3` | thinking | minimal, medium, high. | medium |

- ChatGPT and Codex UI labels: Light (= low), Medium, High, Extra High (= xhigh), Max, and Ultra (parallel subagents).
- In ChatGPT Pro, the "Pro" position of the slider equals Ultra.
- In Claude Code, select the level with `/effort`. Ultracode is a Claude Code setting, not an effort level.

## Open questions

Known gaps in this stack. Do not read a missing pick as a recommendation.

- Practitioner claims are not mapped to a specific post yet. The six X posts under `sources` (type practitioner) back them as a pool; map each to the rules it supports.
- planning has no evidence at all.
- Personal assistant: GPT-6.3 Astra is reported as poor, but there is no positive pick.
- No pick yet for: writing, research, cheap model for subagents or bulk work.
- computer_use has a single candidate and no comparison with other vendors.
- The 105-bug practitioner test scored GPT-6.2 Sol (xhigh) at 49/105, equal to Claude Fable 5.2 (xhigh). v1 listed Sol as avoid while recommending Fable xhigh as review fallback. Unresolved, so Sol is not in `avoid`.
- api_id is null for several models (Gemini 4 Neon/Carbon, GPT-6.1 Terra, GPT-6.2 Sol, GPT Image, FLUX). Fill from vendor docs.
- Default effort of GPT-6.3 Astra is not recorded.

## Sources

- **benchmark**: [arena-webdev](https://arena.ai/leaderboard/code/webdev), [arena-agent](https://arena.ai/leaderboard/agent), [aa-models](https://artificialanalysis.ai/leaderboards/models), [aa-image](https://artificialanalysis.ai/image/leaderboard/text-to-image)
- **vendor**: [openai-astra-63-intro](https://openai.com/index/introducing-gpt-6-3-astra), [openai-astra-63-model](https://developers.openai.com/api/docs/models/gpt-6.3-astra), [openai-astra-62-model](https://developers.openai.com/api/docs/models/gpt-6.2-astra), [openai-models](https://developers.openai.com/api/docs/models), [openai-reasoning](https://developers.openai.com/api/docs/guides/reasoning), [openai-latest-model](https://developers.openai.com/api/docs/guides/latest-model), [openai-codex-models](https://developers.openai.com/codex/models), [openai-codex-changelog](https://developers.openai.com/codex/changelog), [openai-image-guide](https://developers.openai.com/api/docs/guides/image-generation), [openai-chatgpt-model-choice](https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt), [anthropic-fable-52](https://platform.claude.com/docs/en/models/fable-5-2/overview), [anthropic-opus-55](https://platform.claude.com/docs/en/models/opus-5-5/overview), [anthropic-effort](https://platform.claude.com/docs/en/build-with-claude/effort), [claude-code-model-config](https://code.claude.com/docs/en/model-config), [claude-code-changelog](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md), [google-thinking](https://ai.google.dev/gemini-api/docs/thinking), [google-models](https://ai.google.dev/gemini-api/docs/models), [google-nano-banana-3](https://aistudio.google.com/docs/models/gemini-nano-banana-3), [bfl-flux-31](https://bfl.ai/blog/flux-3-1)
- **press**: [ppc-skydive](https://ppc.land/openais-skydive-lets-chatgpt-drive-a-mac-but-pro-users-in-europe-wait/)
- **practitioner**: [x-huryn-1](https://x.com/PawelHuryn/status/2131505229463961958), [x-huryn-2](https://x.com/PawelHuryn/status/2132477426252784012), [x-shumer](https://x.com/mattshumer_/status/2131543156097167558), [x-theo](https://x.com/theo/status/2132289660064067836), [x-myers](https://x.com/jonmyers/status/2132349163451118019), [x-mehul](https://x.com/mehulmpt/status/2131685789834850565)

## Maintaining this

Edit [`stack.yaml`](stack.yaml), run `python3 scripts/render.py`, commit both files. Rules for agents are in [`AGENTS.md`](AGENTS.md); the weekly procedure is in [`UPDATE.md`](UPDATE.md).
