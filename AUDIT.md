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
