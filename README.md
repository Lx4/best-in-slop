# BiS — Best in Slop

*Best in Slot, for your AI equipment: the correct model, exact version and effort for each job.*

**Last updated: 2026-12-17**

This document uses ASD-STE100 Simplified Technical English.

This document shows which AI model (exact version + reasoning effort) to use for which job. It is updated weekly. Each pick specifies an exact model, version and reasoning-effort level. This is necessary because sibling versions (for example, GPT-6.2 Astra and GPT-6.3 Astra) have very different performance.

> Statements marked *(practitioner opinion)* come only from isolated practitioner posts on X. They do not come from benchmarks or vendor documentation.

## Pinned tier list

### 🎨 Artifacts, web, UI
- **First choice: GPT-6.3 Astra, effort high** — Codex or ChatGPT. It is #1 on Arena WebDev (1,949). OpenAI reports that reviewers preferred its sites to GPT-6.2 Astra in nearly 4 of 5 comparisons.
- **Alternative: Claude Opus 5.5, effort high** (or Claude Fable 5.2, effort high) — Claude Code. Use it when the result must follow a design system. *(practitioner opinion: reports that Astra does not follow an existing design system)*
- **Cheaper: Gemini 4 Neon, thinking xhigh** — API / Gemini app. It costs $2.44 per task on Arena WebDev.
- ❌ GPT-6.2 Astra (1,776 on WebDev, 4th).

### 🤖 Dev with agents
- **Code execution / implementation: Claude Opus 5.5, effort high** — Claude Code. It is a strong implementation model. It avoids the overengineering tendency that practitioners report for Astra when it writes code. *(Astra's overengineering: practitioner opinion, also reported in practitioner bug-audit reports)*
- **Long unattended runs: Claude Fable 5.2, effort xhigh** — Claude Code. Enter `/model fable`, then enter `/effort xhigh`. It is #1 on Agent Arena (1,433). Set the effort manually, because Claude Code sets Fable 5.2 to medium by default.
- **Small, easily verifiable tasks: GPT-6.3 Astra, effort medium** — Codex. It is fast and cheap (Agent Arena: 1,270 at $0.80/task), but it tends to overengineer. Keep the scope small, and review the diff.
- **Cheaper default: Claude Opus 5.5, effort medium** — Claude Code. This is the Claude Code default. Anthropic reports that Opus 5.5 at medium equals or exceeds Opus 5 at high on coding.
- **Performance optimization: Gemini 4 Neon, thinking high (default)** — API / Gemini app. *(practitioner opinion)*
- ❌ GPT-6.3 Astra for long unattended work *(practitioner opinion: it often needs supervision)*; GPT-6.2 Astra.

### 🧭 Planning and architecture
- **First choice: Claude Fable 5.2, effort high** — Claude Code.
- **Alternative: Claude Opus 5.5, effort high** — Claude Code. For example, use it to orchestrate GPT-6.3 Astra workers *(practitioner opinion)*.

### 🔍 Code review and bug hunting
- **First choice: Claude Opus 5.5, effort high** — Claude Code. Claude Code recommends high when verification is important or edge cases are probable.
- In a practitioner test with 105 bugs, Astra 6.3 (max) found the most bugs. But many of its additional findings were noise. Practitioners trusted Opus 5.5 to triage the findings.
- **Alternative: Claude Fable 5.2, effort xhigh** — for delicate changes.
- **Maximum bug finding: GPT-6.3 Astra, effort max** — use it only when Opus 5.5 triages the results.
- ❌ GPT-6.2 Sol (xhigh): 49/105 in that test. This result is equal to Fable 5.2 xhigh.
- Note: since Claude Code 2.1.348, `/code-review` on Opus 5.5 and Fable below max effort hides minor findings. To show them, add `--include-nits`.

### 🖼️ Images
- **First choice: GPT Image 2.6 Sunburst, complexity high (default)** — API or ChatGPT. It is #1 on the Artificial Analysis image leaderboard (Elo 1,264). It costs ~$211 / 1k images.
- **Alternative: Nano Banana 3 (`gemini-nano-banana-3`), thinking high** — ~$34 / 1k images, Elo 1,212.
- **Budget: FLUX 3.1 Image (Fast)** — $15 / 1k images.
- ❌ GPT Image 2.5 Sunburst, Nano Banana 2.1 (newer versions replaced them).

### 🎬 Video and audio input
- **Understanding: GPT-6.3 Astra, effort medium** — ChatGPT or Codex. It has native audio input and video understanding.
- **Editing: GPT-6.3 Astra, effort high** — Codex. OpenAI states: "substantially better at creating and editing videos and animations". The statement "Fable better for editing" is *(practitioner opinion)*, and the reports are mixed.

### 🖥️ Computer use
- **GPT-6.1 Terra, effort medium (default)** — it powers Skydive, the real-time computer use feature from OpenAI. Availability is different for each plan and region.

### 🚫 Avoid
- GPT-6.3 Astra as a personal assistant or for long unattended work *(practitioner opinion)*.
- GPT-6.2 Astra: it has lower scores on WebDev and Agent Arena, no native audio/video, and no Persistent mode.
- Claude Opus 5 and older Opus: they are less capable and more expensive than Opus 5.5.

## Effort levels per model

| Model | Documented levels | Default |
| --- | --- | --- |
| GPT-6.3 Astra | low, medium, high, xhigh, max (+ Persistent mode) | — |
| GPT-6.2 Astra / GPT-6.2 Sol | rejects `none`; Sol listed low → max | — |
| GPT-6.1 Terra | none, low, medium, high, xhigh, max | medium |
| Claude Fable 5.2 | low, medium, high, xhigh, max | high (API); medium (Claude Code) |
| Claude Opus 5.5 | low, medium, high, xhigh, max | medium |
| Gemini 4 Neon | low, medium, high, xhigh | high |
| Gemini 4 Carbon | low, medium, high | medium |
| GPT Image 2.6 Sunburst | complexity low, medium, high | high |
| Nano Banana 3 | thinking minimal, medium, high | medium |

In ChatGPT and Codex, the UI labels are Light (= low), Medium, High, Extra High (= xhigh), Max and Ultra (parallel subagents). In ChatGPT Pro, the "Pro" position of the slider is equal to Ultra. In Claude Code, select the level with `/effort`. Ultracode is a Claude Code setting. It is not an effort level.

## Changes since last update

- 2026-12-17: initial version.
- Since the 2026-12-15 snapshot, no new frontier model was released. Agent Arena now ranks Claude Opus 5.5 (Max) 2nd (1,361), before GPT-6.3 Astra (Max) at 3rd (1,340). The WebDev scores changed (Astra 1,949, Opus 5.5 1,818, Fable 5.2 1,817), but the order is the same.

## Sources


- https://openai.com/index/introducing-gpt-6-3-astra
- https://developers.openai.com/api/docs/models/gpt-6.3-astra
- https://developers.openai.com/api/docs/models/gpt-6.2-astra
- https://developers.openai.com/api/docs/models
- https://developers.openai.com/api/docs/guides/reasoning
- https://developers.openai.com/api/docs/guides/latest-model
- https://developers.openai.com/codex/models
- https://developers.openai.com/codex/changelog
- https://developers.openai.com/api/docs/guides/image-generation
- https://help.openai.com/en/articles/20001354-choosing-a-model-in-chatgpt
- https://platform.claude.com/docs/en/models/fable-5-2/overview
- https://platform.claude.com/docs/en/models/opus-5-5/overview
- https://platform.claude.com/docs/en/build-with-claude/effort
- https://code.claude.com/docs/en/model-config
- https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md
- https://ai.google.dev/gemini-api/docs/thinking
- https://ai.google.dev/gemini-api/docs/models
- https://aistudio.google.com/docs/models/gemini-nano-banana-3
- https://bfl.ai/blog/flux-3-1
- https://arena.ai/leaderboard/code/webdev
- https://arena.ai/leaderboard/agent
- https://artificialanalysis.ai/leaderboards/models
- https://artificialanalysis.ai/image/leaderboard/text-to-image
- https://ppc.land/openais-skydive-lets-chatgpt-drive-a-mac-but-pro-users-in-europe-wait/
- https://x.com/PawelHuryn/status/2131505229463961958
- https://x.com/PawelHuryn/status/2132477426252784012
- https://x.com/mattshumer_/status/2131543156097167558
- https://x.com/theo/status/2132289660064067836
- https://x.com/jonmyers/status/2132349163451118019
- https://x.com/mehulmpt/status/2131685789834850565
