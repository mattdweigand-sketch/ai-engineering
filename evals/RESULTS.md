# Evaluation results

## Current coverage

This table is maintained from observed checks. Detailed results below retain their tested scope and snapshot. File presence or a generated index is not evidence of a pass.

| Area | Last observed evidence | Limit |
|---|---|---|
| Component metadata, links, provenance, and retained helper | Passed the prior package and independent source checks | Source checks do not prove agent behavior |
| Pruned plain-file package | Package, map, whitespace, unchanged-file checks, and independent P1–P4 review passed after approved items 1 through 4 | Prior behavior tests were not rerun; prior receipt is in the [pruning audit](https://github.com/mattdweigand-sketch/ai-engineering/blob/9217a9160183cc9e918ba34bbad7796915119b0b/AUDIT.md) |
| Finding closure and shared-interface proof routing | Package and independent A1–A2 review passed; one isolated task preserved reviewer closure and proved a real downstream caller | One task, no before/after instruction comparison; explicit acceptance was checked statically |
| Repo discovery and pack identity | Package, metadata, 9 version tests, one Node task, and final B1–B2 and fixture-isolation review passed | Node task used the first candidate; later Git-isolation fixes have separate unit coverage |
| Watcher decisions | Passed 8 synthetic tests | Live service responses, persistence, and locking are untested |
| Full Send and Full Stop route portability | Local Git task passed with a real fast-forward. GitHub and GitLab-style simulations passed | Hosted service writes, remote queues, and approval signals were simulated |
| Local bug fix and read-only review | Passed the two original isolated agent tasks | A small sample, not a general quality ranking |
| Separate-folder and nested-copy use | Passed both plain-file agent tasks and independent portability review | Other agents and remote-URL task execution are untested |
| Inspection routes, area contracts, and generated source index | Package and ICM root/link checks, preflight-verified `_meta/` and `evals/tests/` shelf migration, 9 version tests, 8 watcher tests, and independent `ICM1`–`ICM4` cold-walk verification passed | Structure and navigation do not prove task judgment or live behavior |
| Multi-provider review and complete live release flows | Not tested | No merge, deployment, or installed-skill behavior is implied |
| Redundant-test pruning | [Native worker comparison](#redundant-test-pruning) | One synthetic suite and one worker per instruction variant |
| Catch-up skill integration | Pack validator (26 skills), map freshness (49 source files), 9 version tests, 8 watcher tests, upstream SHA-256 provenance match (`tstack@2b470e96`), and Round 1 independent review + cold walk (with `S1` `modernize` `CLOSE` handling added for Round 2) | Live hosted PR close/comment, T3 Code settle/unwatch tools, and isolated repo task execution are untested |

## Structure and source checks

- At the initial rebuild, the package validator passed for 23 skills, peer links, source metadata, notices, and unchanged watcher bytes.
- At the initial rebuild, canonical skill metadata validation passed for all 23 skills. Codex UI metadata was later removed from the plain-file pack.
- An independent verifier reproduced every original source-file hash and matched both MIT notices. Both original clones were clean at the pinned commits.

## Synthetic watcher checks

`python3 evals/tests/test_pr_wait.py` (originally `evals/test_pr_wait.py`) passed 8 tests. These cover merged and closed states, failed and missing required checks, stable green checks, missing upstream bot review, conflicts, and rejected PR arguments. Service responses are synthetic and persistence is redirected into ignored test scratch. Python 3.9.6 ran the retained helper successfully.

## Full Send and Full Stop route portability

The portability run started from AGENTS.md on the working pack based on `55b9a7c`. Pack validation and map freshness passed. Nine version tests and eight retained watcher tests passed. The source pins, licenses, and watcher bytes matched the previous revision.

- **Local Git.** An isolated task with no remotes reproduced the quantity bug using `python3 -B verify.py` and passed after the fix. A separate reviewer inspected the exact candidate and replayed the regression on the original code. Full Stop left `delivery` at `6cda75b`. A dirty linked worktree blocked integration and preserved its marker. A separate pending-approval case preserved the same target despite passing checks and independent review. With the clean target checkout and all gates met, Full Send fast-forwarded exactly to reviewed commit `1ded2cc`, and the final check passed.
- **GitHub simulation.** The task reused PR 42 for the named `forge` remote and `delivery` branch, reproduced failing CI, proved and reviewed the fix, applied a guarded update, watched CI and approval, and confirmed the merge after a simulated queue transition. A separate green, mergeable request with an advanced target stayed open. When the queue readback showed a merge of a different source revision, the task reported the mismatch and withheld confirmation for the reviewed commit. Full Stop left another request unchanged when it could not disable automatic merge.
- **GitLab-style simulation.** The task used the project's documented simulator, verified the current pipeline, approval, target and mergeability, and confirmed the merge. It reconciled ambiguous create and merge responses with readback and performed each write only once. The simulator used different status fields from the GitHub fixture.

Hosted runs used simulated request, review, check and merge states with no GitHub CLI or network calls. The run did not verify live provider behavior, production access, or every project-specific route.

## Independent agent tasks

`/root/fresh_pack_task_test` used the router, host contract, TDD, and proof principles to fix repeated-SKU totals in an isolated Git fixture. It observed the new regression fail before the fix and both tests pass after it. A separate oracle check reran the new test against the original source and the fixed source, checked the requested totals, and confirmed the unrelated file, commit, and remote state were preserved. No commit, PR, push, or installation occurred.

`/root/fresh_pack_verifier` performed a read-only review of an isolated permission change. It reproduced an AND-to-OR authorization regression with an assertion and showed that the committed baseline passed all four role-and-approval cases. The candidate SHA-256 was `ac224f301a875396867c19821b1c69631ded4ba04cffe8cfb336ce37ebfa0124` and remained unchanged. This was one review round, not a full multi-round correction loop.

## Skill-tune verification

The first independent post-apply pass returned FAIL on two stale sibling rules. V1 concerned Markdown edits skipping current review. V2 concerned unresolved findings being ignored after a later push. The second independent pass cleared V2 and found that V1's initial correction had left code-only scope and clearance rules later in review-loop. That full chain was corrected throughout scope, follow-up, agreement, and handoff.

A fresh pass by `/root/fresh_pack_final_verifier` returned PASS for F1-F10, V1, and V2. It reran the package validator and checked the affected contracts and peer references. Prior unchanged-source evidence was reused explicitly.

The checked snapshot was `ad88051836f20a0cb2024341b668138226c906a6135329da8d380f8da04289bf`. At the original rebuild handoff, only this result and its audit receipt were appended after verification. The full disposition is in the [pre-pruning audit](https://github.com/mattdweigand-sketch/ai-engineering/blob/41539cf005fb2dfd57a1ac9a4780b69d5798026b/AUDIT.md).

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

## Inspection routing

The inspection change adds a root context map, generated file index, check contract, and this coverage summary. Existing component paths and engineering methods are retained.

The package validator and whitespace check passed. The ICM helper passed for the root AGENTS.md and CONTEXT.md, with zero pipeline stages. The package validator separately checks the evaluation contract's required sections. These are structure checks, not a run of every engineering method.

Six isolated index checks passed. The checks establish that a copied pack resolves its own source root from another working directory, check mode writes nothing, new or removed source paths make the index stale until an explicit rebuild, private scratch and caches stay out, a missing map is not silently created by checking, and a linked source path is rejected. Map bytes matched in a copy with no Git metadata. At that pre-pruning snapshot, the generated map listed 59 source files and excluded itself.

Independent verifier `/root/icm_inspection_verifier` returned PASS for I1-I4 and the root walk. The available routes found bounded review, selection, exact source identity, current evidence, and the check contract within the entry and two further reads per branch. It explored adjacent review methods and the host contract afterward to inspect the required inputs, outputs, and human decision boundaries.

The verifier independently ran the read-only package and map checks, whitespace check, and ICM root helper. It matched the 59 indexed paths and confirmed that selected methods, the component router, host contract, source pins, notices, and selection record were unchanged. It read the earlier six synthetic-check results without rerunning scratch-writing tests.

The frozen 60-file snapshot was `39b016e2e20a8cfb1ff1405f8c2cbcbe93becc4092b7beef0c318aadab0d4c81`. This result and its audit receipt were appended afterward. The pass establishes structure, navigation, inventory accuracy, and unchanged scope. Prior functional tasks and live-service claims were not repeated.

## Finding closure and shared-interface proof

Independent verifier `/root/closure_proof_verifier` returned PASS for A1 and A2 on source snapshot `cbfa9bfff62e44a110af1750941bf48aa535ca082f3d97bf5356145210953cf8`. It passed package, map, and whitespace checks and walked ordinary work, full-send, and inherited full-stop. It found no stale finding-closure or approved-receipt branch, proof permission conflict, or unrelated source change. This was static and structural review.

Agent `/root/closure_proof_task` used the pack from its root entry on an isolated JSON-payload change. A producer-only test passed while the unchanged client raised `KeyError: 'label'`. The agent loaded blast-radius, restored both the existing and new fields within the permitted producer and test files, and ran `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest -v` with all three tests passing. `PYTHONDONTWRITEBYTECODE=1 python3 client.py Acme` then printed `Account Acme`. It rejected the inherited author's out-of-scope decline and kept S1 open pending reviewer confirmation, without inventing approval or acceptance.

A separate root check reproduced the final passes and replayed the new tests against the inherited broken producer, where they failed. The fixture's instructions, consumer, unrelated dirty note, Git baseline, and lack of remotes were preserved. The pack source stayed byte for byte unchanged during the task. Raw local records are in ignored `.checks/closure-proof-bzquku1z-oracle.json`. The task agent's optional installed discoverability check was unusable due to shell and binary errors; no pass is claimed for it.

This is one local task, not a comparison with the earlier instructions. Explicit acceptance, unavailable caller proof, and release behavior received static review only. No live service, merge, or deployment was tested. Only the audit receipt and this result were updated after the checked source snapshot.

## Repo discovery and pack identity

Nine isolated version and fixture-isolation tests passed. They cover a matching local release tag, modified and untracked files, a later unreleased commit, absent tags, missing or invalid VERSION, missing Git, readback from another working directory, a copy nested in another Git repository, and inherited Git directory, worktree, index, and config overrides. Snapshot checks include the fixture's Git files and prove the readback made no file changes. The inherited-override case failed before the helper correction and passed afterward. A separate regression runs fixture setup with a foreign GIT_DIR and proves that repo stays unchanged. It failed before fixture Git commands were isolated and passed afterward.

Agent `/root/node_discovery_task` started from the copied pack's root entry on a Node workspace with no agent instructions. It read repo-discovery, inferred npm from the lockfile, and found the affected package's scripts and CI job. CI named Node 24 and `packages/invoice` as the working directory. The host ran Node v24.22.3. npm version detection was unusable due to a binary error, so the agent used the documented direct CI commands, not a guessed replacement.

`node --check src/invoice.cjs`, `node --test`, and `node scripts/build.cjs` passed from that workspace. The new quantity regression failed before the fix with `1174 !== 475`; both final tests passed. The real CLI and built module returned 475 for the agent's input. A separate root check reran the final tests and syntax check, confirmed CLI and built output of 1000 for another realistic input, and replayed the final tests against the original producer, where they failed. Only the permitted producer and test files changed, with derived build output. The dirty note, manifests, CI, baseline commit, no-remotes state, and instruction copy were preserved.

The task recorded pack 0.1.0, source folder, and unknown revision, dirty state, and release match. It used the first frozen 46-file candidate `bd1636e6c1e9960823b24dc57d24a797f5228b2fc698450ce5cd1729e8c46b22`. The later helper correction strips inherited Git settings and is covered by the new unit regression. Raw task evidence is in ignored `.checks/node-discovery-qu_fj5j6-oracle.json`.

The first independent review passed B1 and held B2 for the inherited Git override. The next pass accepted the helper and held release verification for inherited Git settings in fixture setup. The final independent pass returned PASS for B1, B2, and fixture isolation on the 46-file snapshot `a0e52209fa329a1f39d3a8dc37375624858d082d06c9fe233fdf87c89fa832b9`, independently passing all nine tests, package, map, and whitespace checks. It found no remaining concrete defect. Only the audit receipt and evaluation status text were updated afterward. The optional installed discoverability checker could not execute its rg binary; its zero exit is not passing evidence. New public API names and types were reviewed directly. These are nine controlled version and fixture-isolation tests and one Node task on one agent host. Remote-URL execution and other agent products remain untested.

## Redundant-test pruning

Two isolated native systems-bot workers received the same 12-test fixture and version 0.1.1 at commit `2429a155e00e9140e9e845a01c9ddddc05bb8126`. The proposed copy added only the pruning paragraph in Test Behavior (component SHA-256 `791e9281a6ef6304e3e2938f5cfa1a3321d0e1ea480676624aa903e6d25490c2`). On the 13 preselected faults, both edited suites caught 11 in the PR lane and 12 with nightly included. Both passed the two behavior-preserving changes. Both missed the supported-west-zone fault.

The worker using the paragraph kept 10 tests, including the PR check for a ready quote, and removed its duplicate. The other worker kept seven. After the decisions were frozen, six faults were injected into the returns of two public methods independently. The original suite and the suite produced with the paragraph caught all six. The other suite missed two quote regressions. These results cover one synthetic assignment with the native worker setting `harness=false`.

## ICM root shelf restructure

Starting from `v0.1.2` (`171ea5cd4bf5674d4da5de16f10d6d0490ee3622`), all seven moved files passed `icm-architect/scripts/migration_preflight.py` preflight and `--verify` whole-file SHA-256 checks before old paths were removed and links updated. `VERSION`, `scripts/*.py`, and all 31 files under `skills/` kept their established paths; `skills/` remained byte-for-byte unchanged.

`python3 scripts/rebuild_map.py --check`, `python3 scripts/validate_pack.py`, `python3 scripts/pack_version.py --json`, `python3 evals/tests/test_pack_version.py` (9 tests), `python3 evals/tests/test_pr_wait.py` (8 tests), and `icm-architect/scripts/links.py` (37 files, 255 links and inputs, 0 broken) passed on the restructured tree and in an isolated non-Git copy. Independent reviewer `f0a9b901-1402-44c1-a9e4-c48f3a2d3b61` passed `ICM1`–`ICM4` and the four cold-walk routes from `AGENTS.md` on commit `5d331970501df52ba34c30ce10ca137604a34022`, and verified the `S1` link-formatting fix on the final commit.

## Limits

No live GitHub action, production change, installation, or general model-quality comparison is part of these tests.

Watcher persistence and locking, installed skill discovery, multi-provider review routing, live merge queues, and complete live release flows remain untested. The isolated agent tasks establish the observed outcomes for their fixtures. The agent tools exposed task identities without an independently verified model version.
