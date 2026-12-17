---
name: veille
description: Weekly watch for this repo (best-in-slop). Launches a local Grok agent (grok CLI, which can read X) to re-check every rule of stack.yaml against its sources, spot model releases and map practitioner claims to specific posts. Then reviews Grok's work, regenerates the README and shows the diff to the owner before any commit. Can also integrate a results file the owner got from Grok by hand. Use once a week, when a frontier model is released, or when the owner says "lance la veille", "run the watch", "update the stack".
argument-hint: [optional: path of a Grok results file to integrate instead of launching the agent]
---

# /veille: the weekly watch

Goal: keep `stack.yaml` correct without the owner spending time on it. Grok does the research
(it reads X well), Claude reviews and keeps the repo clean, the owner decides.

Read `AGENTS.md` (repo rules, schema) and `UPDATE.md` (the procedure) before touching anything.
This skill does not repeat them.

Report to the owner in the language they write in.

## Two modes

- **No argument**: launch the Grok agent (steps 1 to 4).
- **A file as argument**, or the owner says they already have Grok's output: skip step 1 and
  integrate that file (step 1b).

## 1. Launch Grok

```
bash .claude/skills/veille/run-grok.sh
```

Run it in the background: the watch takes several minutes. The script checks that Grok is signed
in and that the working tree is clean, updates `main`, creates the branch `veille/YYYY-MM-DD`, then
runs Grok headless with `prompt-grok.md`. Grok's report goes to `.git/veille-YYYY-MM-DD.log`.

Exit codes:

- `3` (GROK_NOT_SIGNED_IN): ask the owner to run `grok login`, then run again.
- `4` (DIRTY_TREE): there are uncommitted changes. Show them to the owner. Discard nothing.
- Any other failure when `grok` starts: the CLI options may have changed. Read `grok --help`,
  fix `run-grok.sh`, run again.

Grok edits only `stack.yaml` and `CHANGELOG.md`. It does not commit and does not push.

If `private/x-watch-accounts.md` exists, Grok reads it: it is the owner's list of X accounts to
watch. The `private/` folder is local (ignored through `.git/info/exclude`). Never commit it and
never copy account names from it into a tracked file, except as the URL of a post that backs a
rule.

## 1b. Integrate a results file

The owner sometimes runs Grok by hand and brings back a file. Create the branch
`veille/YYYY-MM-DD` from an up-to-date `main`, then apply the changes the file proposes to
`stack.yaml` and `CHANGELOG.md`, following the schema. Anything that does not fit the schema or
has no URL goes in the report to the owner, not in the YAML.

## 2. Review Grok's work

Grok claims, Claude verifies.

1. `git diff main -- stack.yaml CHANGELOG.md`: read the whole diff. If Grok changed any other
   file, revert that file.
2. `python3 scripts/render.py`: fix every error. Warnings are known gaps.
3. For each changed line, check:
   - a new score, rank, price or model id has a URL in Grok's report;
   - `checked` moved only on rules the report says were verified;
   - no `confidence` was raised on the strength of X posts alone;
   - a pick changed only under the criteria of `UPDATE.md`;
   - no em dash, plain English.
4. Open the source yourself for every pick change, and for two or three other claims picked at
   random. If a source does not say what Grok says it does, revert that change and report it.
5. Grok is an xAI model. Look twice at anything it wrote about Grok models.
6. If one of the four picks on the social preview changed (`web_ui`, `code_long_unattended`,
   `code_review`, `computer_use`), say so: `assets/social-preview.svg` must be redone.

## 3. Report to the owner

Short, in this order:

- picks that change and why (with the source); otherwise "no pick changes";
- what Grok could not verify, and what the review reverted;
- open questions closed or added;
- an idea for a post on X if a change deserves one (the diff of the week is the content).

Then ask for approval before committing.

## 4. Publish, only after approval

Commit `stack.yaml`, `README.md` and `CHANGELOG.md` together, rebase the branch on `main` if
needed, merge it into `main` with a fast-forward, push, check that CI passes, delete the watch
branch. Never push without a yes from the owner in the current session.
