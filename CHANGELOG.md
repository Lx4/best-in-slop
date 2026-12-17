# Changelog

## 2026-12-17 — Initial version

- Created the pinned tier list: the exact model, version and reasoning effort for each use case.
- Dev with agents:
  - Claude Opus 5.5 (effort high) in Claude Code is the first choice for code execution / implementation.
  - Claude Fable 5.2 (effort xhigh) is the choice for long unattended runs.
  - GPT-6.3 Astra (effort medium) in Codex is only for small tasks that are easy to verify. It tends to overengineer.
  - Claude Opus 5.5 (effort medium) is the cheaper default.
- Added `stack.yaml` as the machine-readable version.
- Wrote the English text in ASD-STE100 Simplified Technical English.
