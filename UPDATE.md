# Weekly update procedure

Run this once a week, or when a frontier model is released. It can be given to an agent as is. Read `AGENTS.md` first.

## 1. Look for new releases

Open the vendor model pages and changelogs listed under `sources` (type `vendor`). Note any new model, new version, new effort level, changed default or deprecation since `updated` in `stack.yaml`.

- New model or version: add it to `models`. Set `api_id` only if the vendor page shows it.
- Changed levels or defaults: update the model entry and `effort_notes`.

## 2. Re-check each rule

For each rule in `rules`, open its `evidence` sources.

1. Is `why` still true? Update the numbers (score, rank, price) if they changed.
2. Is the pick still the best candidate for this `when`? Apply the change criteria below.
3. Set `checked` to today's date only for rules you actually verified.

If a source cannot be opened, leave the rule and its `checked` date unchanged and say so in your report.

## 3. When to change a pick

Change a pick only if one of these is true:

- A different model, or the same model at a different effort, now ranks above the current pick on the benchmark that backs the rule.
- The vendor replaced the model with a newer version in the same line, and no evidence shows a regression for this job.
- The pick is no longer available on its surface.
- Evidence of a stronger type than the current `confidence` contradicts the pick.

Do not change a pick because of a practitioner post alone when the current pick is backed by `benchmark` or `vendor`. Record the post in `sources` and add an entry to `open_questions`.

When a pick changes, the old model becomes the fallback or goes to `avoid`, with the reason.

## 4. Work on the open questions

Try to close at least one entry of `open_questions`: map a practitioner post to the rules it supports, fill a missing `api_id`, find evidence for a rule with `confidence: none`, or add a rule for a job with no pick. Delete the entry when it is closed.

## 5. Publish

1. Set `updated` in `stack.yaml` to today's date.
2. Run `python3 scripts/render.py`. Fix every error. Warnings are known gaps.
3. Add a dated entry at the top of `CHANGELOG.md` if a decision changed (see `AGENTS.md`). If nothing changed, write one line: "Re-checked, no pick changed."
4. Commit `stack.yaml`, `README.md` and `CHANGELOG.md` together.

## Report

End with a short report: picks changed and why, rules you could not verify, open questions closed or added.
