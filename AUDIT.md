# Tuning decisions and latest receipt

## Current decisions

- Use this pack as plain Markdown by pointing at it or copying it into a project. No plugin or skill registration is required.
- Keep the task catalog in the [component router](skills/ai-engineering/SKILL.md). The [host contract](skills/ai-engineering/references/host.md) owns target paths, tools, permissions, evidence, and runtime state.
- Keep component methods separate and load them only for the selected task. [SELECTION.md](SELECTION.md) owns the reasons, adaptations, and overlap choices.
- Keep source commits, original hashes, and both MIT notices. [sources.json](sources.json) records upstream bytes, including metadata no longer shipped here. It is not the current file inventory.
- Keep inspection routes and the generated [file map](FILE-MAP.md). [Evaluation results](evals/RESULTS.md) own check coverage and its limits.

Resolved tuning history and earlier independent receipts remain in [Git history](https://github.com/mattdweigand-sketch/ai-engineering/blob/41539cf005fb2dfd57a1ac9a4780b69d5798026b/AUDIT.md).

## Latest pruning pass

Scope is Matt's approved items 1 through 4 against commit `41539cf005fb2dfd57a1ac9a4780b69d5798026b`. The five principle methods remain in their existing folders. All engineering methods are unchanged. Prior locations and quotes below refer to that commit.

| Finding | Bucket | Action | Prior location and evidence | Applied change |
|---|---|---|---|---|
| P1 Remove the path diary | Duplicate | delete | `CHANGES.md`, “Removed old draft paths” | Removed the file and its navigation entry. Git owns path history. |
| P2 Remove Codex UI metadata | Perishable | delete | `skills/*/agents/openai.yaml`, `display_name` and `allow_implicit_invocation` | Removed all 18 files. Plain-file use needs neither UI labels nor invocation metadata. |
| P3 Keep the audit current | Reference | shorten | `AUDIT.md`, “The first independent skill-tune verifier” | Replaced resolved pass-by-pass history with current decisions, this receipt, and a link to the prior version. |
| P4 Remove copied-line metrics | Reference | delete | `SELECTION.md`, “They measure preservation, not skill quality.” | Removed the percentage table and its sibling mentions. Selection reasons and source hashes remain. |

## Verification receipt

The package validator and `git diff --check` passed. The rebuilt map lists 40 source files plus itself. All 32 retained method, tool, test, and source files match the prior commit byte for byte. The 19 approved file removals and percentage-table removal were checked directly.

Independent verifier `/root/pruning_verifier` returned PASS for P1 through P4 and the reading-path walk. It checked the 41-file snapshot `bcb98f20fe1bb9ba31b0d02f756a239510d4b53b0bfe03892284433e42fa44c2`, reproduced the package, map, whitespace, and unchanged-file checks, and found no broken local links, stale current inventory claims, or owner conflicts. Its AGENTS to router to review-loop to host walk retained target, scope, evidence, outputs, and action limits.

Only this receipt, the evaluation status, and the verifier's suggested clarification that principle methods remain in their existing folders were updated after review. Earlier behavior tests were not rerun and retain their recorded versions and limits in [evals/RESULTS.md](evals/RESULTS.md).
