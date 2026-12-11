# Pack checks

Check the instruction library at the level the change affects. A structure pass, an isolated agent task, and a live service run prove different things.

## Inputs

- Working (this run): `AGENTS.md`, `CONTEXT.md`, and the scoped component or routing files under change.
- Reference (every run): `_meta/sources.json` ([source metadata](../_meta/sources.json)) when provenance or retained code changes.
- Reference (every run): `evals/RESULTS.md` ([current evidence](RESULTS.md)) and only the relevant prior receipt in `evals/audit.md` ([audit](audit.md)).
- Working scratch (optional): synthetic fixtures under ignored `.checks/` when a behavior or reading path needs a task run.

Do not load customer records, production credentials, unrelated project data, or every historical transcript to check this pack.

## Process

| Change or claim | Command or check | What it establishes |
|---|---|---|
| Paths, links, metadata, or retained helper | `python3 scripts/validate_pack.py` from the pack root | Component structure, local links, source metadata, notices, retained helper bytes, and source-index freshness |
| Regenerated file inventory | `python3 scripts/rebuild_map.py --check` from the pack root | The generated `_meta/_index.md` file list matches its declared sources without writing |
| Pack version readback | `python3 evals/tests/test_pack_version.py` from the pack root | Own-root Git identity, nested copies, version errors, and read-only behavior in isolated fixtures |
| Watcher decision behavior | `python3 evals/tests/test_pr_wait.py` from the pack root | Synthetic watcher paths; this writes only test scratch under `.checks/` |
| An instruction or reading-path change | Follow the changed route from `AGENTS.md` in a separate context and isolated fixture | The observed task and boundaries, within that sample |
| A skill-tune apply | Independent verifier under Matt's skill-tune workflow | Disposition of the actual findings and affected owner-consumer relationships |
| Integration routing or gate change | Walk Full Send and Full Stop from `AGENTS.md` using the fixtures below | The observed route, readiness, and destination readback for an isolated task |

Run required project-specific checks in the relevant target when testing an engineering task. Do not substitute the pack's tests for that project's tests. When an instruction copy is part of a test, compare its files before and after and preserve the project's existing guidance and unrelated work.

### Integration route fixtures

- Use a local Git repo with no remotes and a non-default target name. Reproduce and fix a check failure, obtain independent candidate review, and verify that an authorized Full Send advances the target exactly to the reviewed commit. Check that Full Stop, a pending approval, and a dirty or occupied target leave the target unchanged. If the target advances or the candidate changes, old proof and approval cannot authorize integration.
- Simulate a GitHub destination with a remote named something other than `origin`. Reuse an existing request, watch a failed check through a verified fix, and read back a queued merge. Simulate a green and mergeable request whose target advanced without an enforced freshness rule and a queued request that merges a different source revision. Check that Full Stop refuses to update a request whose automatic integration cannot be disabled within scope. Exercise the bundled helper separately with its retained watcher tests.
- Simulate another hosted service with its own documented request, check, approval, and merge-result operations. Exercise a pending or failed check and guarded merge, with no GitHub command. With an uncertain write, reconcile before retrying. Missing access or mismatched destination cannot select a different write route.

## Outputs

[RESULTS.md](RESULTS.md) owns current coverage and observed results. For each new result, name the check or task, version or snapshot, actual outcome, evidence type, and material gaps. Keep detailed run artifacts in `.checks/` or the owning host's retained records, then record the generalized result here.

Mark a required check pending when it has not run, failed when it failed, and passed only for the coverage actually observed. Reused evidence retains its original version and limits. `[_meta/_index.md](../_meta/_index.md)` never supplies a validation status.

## Human check

Local source checks add no human pause. Respect the actual task's permissions for new test methods, outside resources, or live systems. Running these checks grants no installation, merge, or deployment authority.
