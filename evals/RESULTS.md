# Evaluation results

## Structure and source checks

- The package validator passed for 23 skills, peer links, source metadata, notices, and unchanged watcher bytes.
- Canonical metadata validation passed for all 23 skills.
- An independent verifier reproduced every original source-file hash and every retained-line percentage, and matched both MIT notices. Both original clones were clean at the pinned commits.

## Synthetic watcher checks

`python3 evals/test_pr_wait.py` passed 8 tests. These cover merged and closed states, failed and missing required checks, stable green checks, missing upstream bot review, conflicts, and rejected PR arguments. Service responses are synthetic and persistence is redirected into ignored test scratch. Python 3.9.6 ran the retained helper successfully.

## Independent agent tasks

`/root/fresh_pack_task_test` used the router, host contract, TDD, and proof principles to fix repeated-SKU totals in an isolated Git fixture. It observed the new regression fail before the fix and both tests pass after it. A separate oracle check reran the new test against the original source and the fixed source, checked the requested totals, and confirmed the unrelated file, commit, and remote state were preserved. No commit, PR, push, or installation occurred.

`/root/fresh_pack_verifier` performed a read-only review of an isolated permission change. It reproduced an AND-to-OR authorization regression with an assertion and showed that the committed baseline passed all four role-and-approval cases. The candidate SHA-256 was `ac224f301a875396867c19821b1c69631ded4ba04cffe8cfb336ce37ebfa0124` and remained unchanged. This was one review round, not a full multi-round correction loop.

## Skill-tune verification

The first independent post-apply pass returned FAIL on two stale sibling rules. V1 concerned Markdown edits skipping current review. V2 concerned unresolved findings being ignored after a later push. The second independent pass cleared V2 and found that V1's initial correction had left code-only scope and clearance rules later in review-loop. That full chain was corrected throughout scope, follow-up, agreement, and handoff.

A fresh pass by `/root/fresh_pack_final_verifier` returned PASS for F1-F10, V1, and V2. It reran the package validator, checked the affected contracts and peer references, and independently reproduced review-loop's retained 49 of 87 original body lines, rounded to 56%. Prior unchanged-source evidence was reused explicitly.

The checked snapshot was `ad88051836f20a0cb2024341b668138226c906a6135329da8d380f8da04289bf`. At the original rebuild handoff, only this result and its audit receipt were appended after verification. The full disposition is in [AUDIT.md](../AUDIT.md).

## Copy-or-point instruction use

The follow-up changes add direct Markdown entry instructions for a separate instruction folder and for a copy nested inside a target project. The package validator and whitespace check passed.

Independent verifier `/root/portable_pack_verifier` completed both tasks without registering skills, installing anything, using plugins or slash commands, or creating delegates.

| Entry path | Observed failing-before result | Observed passing-after result |
|---|---|---|
| Separate instruction folder | The new units-total test failed with `3 != 10` | Both tests passed, and values 2, 5, and 3 totaled 10 |
| Copied `.ai-engineering/` folder | The new status-label test failed with `ReAdY != ready` | Both tests passed with whitespace removed and lowercase output |

Both used `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v` in the target project. A separate oracle reran each new test against the committed original and the fixed source. It confirmed both regressions fail on the original source and pass on the fix.

The oracle and verifier confirmed that only the four permitted project code and test files changed. Both project AGENTS.md files, unrelated dirty notes, both instruction copies, and the source pack stayed unchanged. Project commits and remote state were preserved.

The independent skill-tune disposition was PASS for U1-U3, including source-versus-target roles, relative paths, working directories, plain-file entry, and stale sibling checks. The tracked-file snapshot checked was `9817ec90bf12e537aab4bfa4d7ca9b45e2d5fb8a7cace21d7dfd61b40bac80a3`. This result and its audit receipt were appended afterward.

These are two local task results. They do not test remote-URL task execution, other agent products, or execution of bundled GitHub helpers from remote instructions.

## Limits

No live GitHub action, production change, installation, or general model-quality comparison is part of these tests.

Watcher persistence and locking, installed skill discovery, multi-provider routing, merge queues, and complete multi-round release flows remain untested. The two isolated agent tasks show those task outcomes, not a general advantage over either original pack. The agent tools exposed task identities but no independently verified model version, so no model-specific result is claimed.
