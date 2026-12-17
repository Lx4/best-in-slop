#!/usr/bin/env python3
"""Check that a watch run stayed inside its scope: sourcing, not decisions.

    python3 check-scope.py REPO [BASE]     # BASE defaults to main

Compares the working tree of REPO with BASE. Exit 0 if the run is in scope,
exit 5 with one line per violation if not. Run a copy of this script taken
before the research agent started, not the copy in the tree it could edit.

In scope: the files stack.yaml and CHANGELOG.md. In stack.yaml: `sources`,
`open_questions`, `models`, `effort_notes`, `updated`, and on a rule or an
avoid entry the fields `why`, `evidence` and `checked`.
Out of scope: everything else, in particular `pick`, `fallbacks`, `when`,
`how`, `confidence`, `evidence_effort`, and adding or removing a rule or an
avoid entry.
"""
import subprocess
import sys
from pathlib import Path

import yaml

ALLOWED_FILES = {"stack.yaml", "CHANGELOG.md"}
FREE_TOP_KEYS = {"sources", "open_questions", "models", "effort_notes", "updated", "rules", "avoid"}
FREE_ITEM_KEYS = {"why", "evidence", "checked"}


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], check=True, capture_output=True, text=True).stdout


def locked(item):
    return {k: v for k, v in item.items() if k not in FREE_ITEM_KEYS}


def main():
    repo = sys.argv[1]
    base = sys.argv[2] if len(sys.argv) > 2 else "main"
    bad = []

    changed = set(git(repo, "diff", "--name-only", base).split("\n"))
    changed |= set(git(repo, "ls-files", "--others", "--exclude-standard").split("\n"))
    for f in sorted(changed - ALLOWED_FILES - {""}):
        bad.append(f"file outside the scope: {f}")

    old = yaml.safe_load(git(repo, "show", f"{base}:stack.yaml"))
    try:
        new = yaml.safe_load((Path(repo) / "stack.yaml").read_text())
    except yaml.YAMLError as e:
        print(f"stack.yaml does not parse: {e}")
        sys.exit(5)

    for key in sorted(set(old) | set(new)):
        if key not in FREE_TOP_KEYS and old.get(key) != new.get(key):
            bad.append(f"`{key}` changed")

    old_rules = {r["job"]: r for r in old["rules"]}
    new_rules = {r["job"]: r for r in new["rules"]}
    for job in sorted(set(new_rules) - set(old_rules)):
        bad.append(f"rule {job}: added")
    for job in sorted(set(old_rules) - set(new_rules)):
        bad.append(f"rule {job}: removed")
    for job in sorted(set(old_rules) & set(new_rules)):
        a, b = locked(old_rules[job]), locked(new_rules[job])
        for k in sorted(set(a) | set(b)):
            if a.get(k) != b.get(k):
                bad.append(f"rule {job}: `{k}` changed")

    if len(old["avoid"]) != len(new["avoid"]):
        bad.append("avoid: an entry was added or removed")
    else:
        for i, (x, y) in enumerate(zip(old["avoid"], new["avoid"])):
            a, b = locked(x), locked(y)
            for k in sorted(set(a) | set(b)):
                if a.get(k) != b.get(k):
                    bad.append(f"avoid {i} ({x.get('model')}): `{k}` changed")

    if bad:
        print("SCOPE_VIOLATION")
        for line in bad:
            print(f"- {line}")
        sys.exit(5)
    print("scope ok: only sourcing fields changed")


if __name__ == "__main__":
    main()
