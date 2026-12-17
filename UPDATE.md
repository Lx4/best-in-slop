# Weekly update procedure

Run this once a week, or when a frontier model is released. Read `AGENTS.md` first.

Two roles. A research agent can do sections 1, 2 and 4: it brings evidence and never changes a pick. Sections 3 and 5 belong to the reviewer and the owner: the owner decides, the reviewer applies and publishes.

## 1. Look for new releases

Open the vendor model pages and changelogs listed under `sources` (type `vendor`). Note any new model, new version, new effort level, changed default or deprecation since `updated` in `stack.yaml`.

- New model or version: add it to `models`. Set `api_id` only if the vendor page shows it.
- Changed levels or defaults: update the model entry and `effort_notes`.

## 2. Re-check each rule

For each rule in `rules`, open its `evidence` sources.

1. Is `why` still true? Update the numbers (score, rank, price) if they changed. Note the effort level each score was measured at.
2. Is the pick still the best candidate for this `when`? If not, write the case in `open_questions` and in your report. Do not change the pick.
3. Set `checked` to today's date only for rules you actually verified.

If a source cannot be opened, leave the rule and its `checked` date unchanged and say so in your report.

## 3. When to change a pick (reviewer and owner)

The reviewer checks each proposal against the list below and recommends. The owner decides. A pick changes only if one of these is true:

- A different model, or the same model at a different effort, now ranks above the current pick on the benchmark that backs the rule.
- The vendor replaced the model with a newer version in the same line, and no evidence shows a regression for this job.
- The pick is no longer available on its surface.
- Evidence of a stronger type than the current `confidence` contradicts the pick.

Do not change a pick because of a practitioner post alone when the current pick is backed by `benchmark` or `vendor`. Record the post in `sources` and add an entry to `open_questions`.

When a pick changes, the old model becomes the fallback or goes to `avoid`, with the reason.

## 4. Work on the open questions

Try to close at least one entry of `open_questions`: map a practitioner post to the rules it supports, fill a missing `api_id`, find evidence for a rule with `confidence: none`, or find candidates for a job with no pick. Delete the entry when it is closed. An entry that needs a decision stays open until the owner decides.

## 5. Publish (reviewer, after the owner's approval)

1. Set `updated` in `stack.yaml` to today's date.
2. Run `python3 scripts/render.py`. Fix every error. Warnings are known gaps.
3. Add a dated entry at the top of `CHANGELOG.md` if a decision changed (see `AGENTS.md`). If nothing changed, write one line: "Re-checked, no pick changed."
4. Commit `stack.yaml`, `README.md` and `CHANGELOG.md` together.

## Report

End with a short report: decisions proposed and the evidence for each, rules you could not verify, open questions closed or added.
