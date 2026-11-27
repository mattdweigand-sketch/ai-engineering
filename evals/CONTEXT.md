# Pack checks

Check the instruction library at the level the change affects. A structure pass, an isolated agent task, and a live service run prove different things.

## Inputs

- The scoped change and affected component or routing files.
- [Source metadata](../sources.json) when provenance or retained code changes.
- [Current evidence](RESULTS.md) and only the relevant prior receipt in [Audit](../AUDIT.md).
- Synthetic fixtures under ignored `.checks/` when a behavior or reading path needs a task run.

Do not load customer records, production credentials, unrelated project data, or every historical transcript to check this pack.

## Process

| Change or claim | Command or check | What it establishes |
|---|---|---|
| Paths, links, metadata, or retained helper | `python3 scripts/validate_pack.py` from the pack root | Component structure, local links, source metadata, notices, retained helper bytes, and file-map freshness |
| Regenerated file inventory | `python3 scripts/rebuild_map.py --check` from the pack root | The generated file list matches its declared sources without writing |
| Pack version readback | `python3 evals/test_pack_version.py` from the pack root | Own-root Git identity, nested copies, version errors, and read-only behavior in isolated fixtures |
| Watcher decision behavior | `python3 evals/test_pr_wait.py` from the pack root | Synthetic watcher paths; this writes only test scratch under `.checks/` |
| An instruction or reading-path change | Follow the changed route from AGENTS.md in a separate context and isolated fixture | The observed task and boundaries, within that sample |
| A skill-tune apply | Independent verifier under Matt's skill-tune workflow | Disposition of the actual findings and affected owner-consumer relationships |

Run required project-specific checks in the relevant target when testing an engineering task. Do not substitute the pack's tests for that project's tests. When an instruction copy is part of a test, compare its files before and after and preserve the project's existing guidance and unrelated work.

## Outputs

[RESULTS.md](RESULTS.md) owns current coverage and observed results. For each new result, name the check or task, version or snapshot, actual outcome, evidence type, and material gaps. Keep detailed run artifacts in `.checks/` or the owning host's retained records, then record the generalized result here.

Mark a required check pending when it has not run, failed when it failed, and passed only for the coverage actually observed. Reused evidence retains its original version and limits. FILE-MAP.md never supplies a validation status.

## Human check

Local source checks add no human pause. Respect the actual task's permissions for new test methods, outside resources, or live systems. Running these checks grants no installation, merge, or deployment authority.
