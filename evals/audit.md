# Tuning decisions and latest receipt

## Current decisions

Canonical entry routes and file ownership live in [AGENTS.md](../AGENTS.md) and [CONTEXT.md](../CONTEXT.md):

- Use this pack as plain Markdown by pointing at it or copying it into a project, with task routing owned by the [component router](../skills/ai-engineering/SKILL.md) and target boundaries owned by the [host contract](../skills/ai-engineering/references/host.md).
- Keep provenance, selection rationale, update procedures, and the generated source index shelved under `_meta/` ([selection.md](../_meta/selection.md), [sources.json](../_meta/sources.json), [updating.md](../_meta/updating.md), [_index.md](../_meta/_index.md)) so root holds only entry catalogs, [README.md](../README.md), and [VERSION](../VERSION).
- Keep verification contracts, observed coverage, tuning receipts, and isolated unit tests under `evals/` ([CONTEXT.md](CONTEXT.md), [RESULTS.md](RESULTS.md), `audit.md`, `tests/`).

Resolved tuning history and earlier independent receipts remain in [Git history](https://github.com/mattdweigand-sketch/ai-engineering/blob/b2a0d1b8c3c731600816783e21e03dd3b0843c24/AUDIT.md).

## Latest apply

Scope is Matt's approved repo-discovery and pack-version changes against commit `b2a0d1b8c3c731600816783e21e03dd3b0843c24`. VERSION starts at 0.1.0, to be tagged at the final checked commit. This change preserves the watcher and existing source pins.

| Finding | Bucket | Action | Prior location and evidence | Recommendation and applied change |
|---|---|---|---|---|
| B1 Discover missing project commands | Durable | retune | `skills/ai-engineering/SKILL.md`, ordinary implementation, “use the target's development path” | Added local repo-discovery and routed incomplete guidance to it. It records commands, directories, setup, evidence, and outcomes without treating discovery as execution authority. |
| B2 Identify the pack and its copied releases | Reference | add provenance | `sources.json`, “sources”; no pack VERSION or copied-folder update route existed | Added VERSION, a read-only own-root readback, once-per-task identity in the host contract, update steps, and release-tag rules. Upstream records remain separate. Copied folders and unavailable Git data stay unverified. |

## Verification receipt

Package validation, new-skill metadata validation, whitespace checks, and nine isolated version and fixture-isolation tests passed. The first independent pass returned B1 PASS and B2 FAIL after reproducing inherited Git settings selecting the target repo for a nested copy. The new adverse test failed before the correction. Identity reads now discard inherited Git overrides while preserving PATH and disable optional Git writes. A second pass found the fixture setup inherited the same overrides. Its foreign-repository regression also failed before correction. Fixture writers now use a clean Git environment too.

The Node task passed from a frozen copied pack. It discovered the workspace commands from manifests and CI, fixed only the two permitted files, and ran syntax, tests, build, and real callers. A separate root check reproduced the final passes, proved the new tests fail on the original bug, and checked scope and copied-pack preservation. It reported version 0.1.0 with the copy's Git identity unknown. The later Git-environment correction changes no discovery instruction and is covered by the new unit case.

Independent verifier `/root/discovery_version_verifier` returned PASS for B1, B2, and fixture isolation on the final 46-file snapshot `a0e52209fa329a1f39d3a8dc37375624858d082d06c9fe233fdf87c89fa832b9`. It independently passed all nine tests, package validation, map freshness, and whitespace checks, confirmed source pins, watcher, and licenses were preserved, and found no remaining owner-consumer conflict. Only this receipt and evaluation status text were updated after review. The release tag is created at the final commit after these checks. [Evaluation results](RESULTS.md) own current coverage and its limits.

## Full Send portability proposal

The documentation-only proposal is archived in [v0.1.1](https://github.com/mattdweigand-sketch/ai-engineering/blob/v0.1.1/FULL-SEND-SPEC.md). The table records the original findings.

| Finding | Bucket | Action | Location and evidence | Recommendation |
|---|---|---|---|---|
| FS1 Separate the workflow from hosted commands | Durable | retune | v0.1.1 Full Send merge gate, “GitHub reports it as mergeable” | Resolve the integration route in the host contract. Preserve the GitHub behavior in its route and define equivalent evidence for local and other hosted routes. |
| FS2 Resolve the review base from the target | Durable | retune | v0.1.1 Review Loop scope, “Find the base after `git fetch origin`” | Pass the resolved target and candidate to Review Loop. Preserve standalone local review with an explicit base or scoped snapshot. |
| FS3 State current release coverage | Reference | add provenance | v0.1.1 Full Send steps, “Babysit the PR” | Keep GitHub as the documented current release route and link the local and other-host work as a proposal. |

The first independent review held FS1 because the proposed GitHub route relied on host checks or a queue for target freshness. The spec now requires an explicit check of the configured target tip and includes a no-queue fixture. Independent verifier `/root/full_send_spec_recheck` passed FS1–FS3 on spec SHA-256 `25667173fdbc6d3af0b79c5a383728eca9468fee9f2ccb57f965ade68bff0600`. Pack, map, whitespace, and local link checks passed. The verifier walked the current GitHub route from the entry point. This receipt covers documentation and navigation. The proposed routes and live services were not exercised.

## Full Send portability implementation

| Finding | Disposition |
|---|---|
| FS1 | Implemented common readiness and route selection. The local reference owns fast-forward and ref readback. The GitHub reference owns provider tools and the existing watcher. Other hosted routes use documented project tools. |
| FS2 | Review Loop uses the bound candidate and diff base for integration, with standalone local, remote, and unborn repository paths. |
| FS3 | The README describes the active routes and links to measured coverage. The proposal is archived in the released tag. |

Independent verifier `/root/portability_verifier` passed FS1–FS3 on snapshot `2bc907f349c5161e5cc7703ce99955643073ff73d32f5c837d8bf464f0a72fe8`, before this receipt was added. It confirmed the hosted authorization boundary, the github.com watcher binding and queue wait, the source revision check after merge, and the evidence limits. Pack validation, map freshness, whitespace, 9 version tests, and 8 watcher tests passed. [Evaluation results](RESULTS.md#full-send-and-full-stop-route-portability) record the real local Git operation and simulated hosted outcomes.

Changed paths cover the README, context, selection, audit and generated file map, both evaluation documents, the router, the host, local Git and GitHub references, and the Full Send, Full Stop, Review Loop, File PR, Babysit PR, and Leaving PR Comments component files. The standalone proposal was removed from the working tree.

## Require proof for redundant-test deletion

The [test behavior component](../skills/principle-test-behavior-not-implementation/SKILL.md) previously said “Rewrite or delete the rest” without requiring a surviving test to catch the same fault. The added paragraph places that decision in the component that owns test retention. It matches the variant used in the [native worker comparison](RESULTS.md#redundant-test-pruning).

## ICM root shelf restructure

Scope is the ICM root folder restructure against `v0.1.2` (`171ea5cd4bf5674d4da5de16f10d6d0490ee3622`), preserving `VERSION`, `skills/**`, and `scripts/*.py` paths for copied-folder and plugin consumers.

| Finding | Bucket | Action | Prior location and evidence | Recommendation and applied change |
|---|---|---|---|---|
| ICM1 Consolidate duplicate root maps and colliding H1 titles | Duplicate | delete | `README.md` `## Repo map`; `# AI Engineering` H1 shared across `AGENTS.md`, `README.md`, and `skills/ai-engineering/SKILL.md` | Placed the single canonical folder map and ICM routing table (`Task`, `Go to`, `Read`, `Do NOT load`) in `AGENTS.md`, replaced the `README.md` duplicate tree with links, and gave `AGENTS.md`, `README.md`, and `_meta/_index.md` distinct H1 titles. |
| ICM2 Shelve flat-root provenance, lifecycle, and index files | Reference | move to reference | Root `FILE-MAP.md`, `SELECTION.md`, `sources.json`, `UPDATING.md`, and `AUDIT.md` | Moved provenance, update runbook, and generated index into `_meta/` (`_index.md`, `selection.md`, `sources.json`, `updating.md`) and moved `AUDIT.md` into `evals/audit.md` via SHA-256 verified `migration_preflight.py` copies. |
| ICM3 Separate Python unit tests from Markdown evaluation shelves | Executable | move to script/test/schema/hook | `evals/test_pack_version.py` and `evals/test_pr_wait.py` mixed at the top of `evals/` | Moved both `unittest` suites into `evals/tests/` and updated `ROOT` parent depth and `evals/CONTEXT.md` commands. |
| ICM4 Prune undocumented ignore entries and backtick check inputs | Durable | retune | `.gitignore` `.venv/`, `.env*`, `.audit/`, `decisions.tsv`; prose-only `evals/CONTEXT.md` `## Inputs` | Trimmed `.gitignore` to active OS/Python caches and `.checks/`, and added exact backticked paths under `evals/CONTEXT.md` `## Inputs` so `links.py` validates them. |

Independent verifier `f0a9b901-1402-44c1-a9e4-c48f3a2d3b61` returned `APPROVE` and `PASS` for `ICM1`–`ICM4` and the cold walk from `AGENTS.md` on candidate commit `5d331970501df52ba34c30ce10ca137604a34022` (tree `57e227a98836e70361594d040ab4659aab53b5fd`), confirming byte-for-byte preservation of `VERSION` and `skills/**`, passing checkout and non-Git copied-folder checks, symlink rejection, 9 version tests, 8 watcher tests, and 254 link/input checks. One Markdown link formatting nit (`S1`, outer backticks around `[_meta/_index.md](../_meta/_index.md)` in `evals/CONTEXT.md`) was fixed before Round 2 final-commit confirmation.

## Add tstack catch-up skill

Scope is integrating `skills/catch-up/SKILL.md` from `t3dotgg/tstack` at commit `2b470e969b7a34a56a1c602d30539fcecba0efa5` (original SHA-256 `da480666b63dcb371ba14f9d0c170797e842f0d40488ea2aebaf54cf742be4c7`, which only added `skills/catch-up/SKILL.md` and updated upstream `README.md` on top of `11e37a74d0a6868c121cd0910ab2b3bd9873b92a`) into `ai-engineering`, preserving `VERSION` and unrelated skills.

| Finding | Bucket | Action | Prior location and evidence | Recommendation and applied change |
|---|---|---|---|---|
| CU1 Separate host-specific bindings from catch-up method | Durable | retune | Upstream `tstack` `skills/catch-up/SKILL.md` hardcoded `origin`, GitHub-only verification, and T3 Code `unwatch_pull_request`/`t3_thread_organize` | Bound target repo, remote, and host tools through [host.md](../skills/ai-engineering/references/host.md), kept T3 Code watch/settle tools host-conditional with receipt fallback, respected explicit user holds and target history policy, and required write readback with unsettled-on-failure handling. |
| CU2 Delegate modernization and PR comments to peer owners | Duplicate | retune | Upstream `catch-up` restated rebase/conflict checks inline and referenced `leaving-pr-comments` by bare name | Linked [modernize](../skills/modernize/SKILL.md) (handling `MODERNIZE`, `REWORK`, `CLOSE`, and holds) and [leaving-pr-comments](../skills/leaving-pr-comments/SKILL.md) for all hosted close and handoff comments. |
| CU3 Record upstream pin and selection overlap | Reference | add provenance | `_meta/sources.json`, `skills/ai-engineering/NOTICE.md`, `_meta/selection.md`, `skills/ai-engineering/SKILL.md`, `AGENTS.md`, `_meta/_index.md` | Updated the `tstack` commit pin to `2b470e969b7a34a56a1c602d30539fcecba0efa5`, added the `catch-up` SHA-256 entry, wired routing and task-skill count (`25`), documented overlap with `modernize` and `takeover` (and exclusion of `pstack` message-recap `catch-up`), and regenerated `_meta/_index.md`. |

Independent reviewer `5f69f90f-d4e1-4211-9a72-bf37c3a76085` (Round 1 on candidate `553ef4023719dd2b4f1cb9db1e886498c969f750`, tree `ffe7cc19f3cddc82ed2d2c8664334dc55e53b2b7`) verified all 15 `tstack` upstream SHA-256 hashes and MIT notice byte-for-byte, passed `validate_pack.py` (26 skills), `rebuild_map.py --check` (49 source files), 9 version tests, 8 watcher tests, link/anchor checks, and cold-walk routing for DROP and CONTINUE `MODERNIZE`/`REWORK`/hold paths, and returned `S1` (`should`: handle `modernize` `CLOSE` disposition explicitly in `2B. CONTINUE`) and `S2` (`nit`: record audit entry and observed coverage). Both findings were addressed for Round 2 final-commit confirmation.
