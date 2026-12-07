# Tuning decisions and latest receipt

## Current decisions

- Use this pack as plain Markdown by pointing at it or copying it into a project. No plugin or skill registration is required.
- Keep the task catalog in the [component router](skills/ai-engineering/SKILL.md). The [host contract](skills/ai-engineering/references/host.md) owns target paths, tools, permissions, evidence, and runtime state.
- Keep component methods separate and load them only for the selected task. [SELECTION.md](SELECTION.md) owns the reasons, adaptations, and overlap choices.
- Keep source commits, original hashes, and both MIT notices. [sources.json](sources.json) records upstream bytes, including metadata no longer shipped here. It is not the current file inventory.
- Keep inspection routes and the generated [file map](FILE-MAP.md). [Evaluation results](evals/RESULTS.md) own check coverage and its limits.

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

Independent verifier `/root/discovery_version_verifier` returned PASS for B1, B2, and fixture isolation on the final 46-file snapshot `a0e52209fa329a1f39d3a8dc37375624858d082d06c9fe233fdf87c89fa832b9`. It independently passed all nine tests, package validation, map freshness, and whitespace checks, confirmed source pins, watcher, and licenses were preserved, and found no remaining owner-consumer conflict. Only this receipt and evaluation status text were updated after review. The release tag is created at the final commit after these checks. [Evaluation results](evals/RESULTS.md) own current coverage and its limits.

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

Independent verifier `/root/portability_verifier` passed FS1–FS3 on snapshot `2bc907f349c5161e5cc7703ce99955643073ff73d32f5c837d8bf464f0a72fe8`, before this receipt was added. It confirmed the hosted authorization boundary, the github.com watcher binding and queue wait, the source revision check after merge, and the evidence limits. Pack validation, map freshness, whitespace, 9 version tests, and 8 watcher tests passed. [Evaluation results](evals/RESULTS.md#full-send-and-full-stop-route-portability) record the real local Git operation and simulated hosted outcomes.

Changed paths cover the README, context, selection, audit and generated file map, both evaluation documents, the router, the host, local Git and GitHub references, and the Full Send, Full Stop, Review Loop, File PR, Babysit PR, and Leaving PR Comments component files. The standalone proposal was removed from the working tree.

## Require proof for redundant-test deletion

The [test behavior component](skills/principle-test-behavior-not-implementation/SKILL.md) previously said “Rewrite or delete the rest” without requiring a surviving test to catch the same fault. The added paragraph places that decision in the component that owns test retention. It matches the variant used in the [native worker comparison](evals/RESULTS.md#redundant-test-pruning).
