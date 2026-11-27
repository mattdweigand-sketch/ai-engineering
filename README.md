# AI Engineering

A reusable set of engineering instructions drawn from pstack and tstack. Point an agent at this repo or copy it into a project.

Start at [AGENTS.md](AGENTS.md). No plugin, installer, or skill registration is needed. The `SKILL.md` files are Markdown instructions that the agent reads as needed.

## Inspect the repo

- [CONTEXT.md](CONTEXT.md) maps the reading paths and file owners.
- [FILE-MAP.md](FILE-MAP.md) lists the distributed files with direct links.
- [Component router](skills/ai-engineering/SKILL.md) shows which instruction to use for each task.
- [Current check coverage](evals/RESULTS.md) separates checked behavior from open gaps.

## Repo map

```text
ai-engineering/
├── AGENTS.md       Start here
├── CONTEXT.md      Reading paths and file owners
├── FILE-MAP.md     Full file list with links
├── VERSION         This pack's release version
├── UPDATING.md     How to update checkouts and copied folders
├── skills/         Task router, engineering methods and source licenses
├── scripts/        Pack checks and file-map generation
├── evals/          Tests, results and known gaps
├── sources.json    Upstream versions and original file hashes
├── SELECTION.md    What was kept and changed
└── AUDIT.md        Current tuning decisions and check results
```

## Point an agent at this repo

Paste this into the agent working on your project. Replace the project path and task.

```text
Read https://github.com/mattdweigand-sketch/ai-engineering/blob/main/AGENTS.md
and use its engineering instructions.
The target project is /path/to/project.
[Describe the task and where to stop.]
```

The agent needs access to the linked files and your project. A local checkout path can replace the URL. The instruction repo supplies the methods. Your project supplies its own code, context, commands, and rules.

## Copy it into a project

Download this repo's source ZIP and unpack it as `.ai-engineering/` inside the project. Keep the `skills/` tree and license notices together. Leave out `.git/`, `.checks/`, and caches when copying a local checkout.

Then paste this into the agent working in that project.

```text
Read .ai-engineering/AGENTS.md and use its engineering instructions.
The target project is the project root, outside .ai-engineering/.
[Describe the task and where to stop.]
```

For later sessions, you can add this pointer to the project's existing agent instructions.

```text
For engineering work, read .ai-engineering/AGENTS.md and follow the selected
instructions within this project's rules.
```

Copying files alone does not tell an agent to read them. Use the prompt or pointer above. The instruction folder remains separate from the files the task changes.

## Version and updates

[VERSION](VERSION) identifies this pack's release, separate from the upstream source versions. Read it once per task and include it with the task's proof or handoff.

For a local checkout or copied folder, run the helper at that pack's path.

```sh
python3 /path/to/ai-engineering/scripts/pack_version.py --json
```

It reports the version and any Git identity belonging to the pack. Copied folders report local edits as unverified. Without Python, read VERSION directly. For repeatable remote use, replace `main` in the entry URL with the release tag `v<version>` and read all instruction files from that same ref.

[UPDATING.md](UPDATING.md) covers updates, preserving local edits, and publishing a release.

## Components

The [component router](skills/ai-engineering/SKILL.md) owns the task catalog. [SELECTION.md](SELECTION.md) explains the source and reason for each retained component. You can also ask the agent to read a specific component directly.

The original task methods stay separate. Read only those needed for the task. Peer links and the shared host contract require the `skills/` collection to stay together.

## Selection and changes

[SELECTION.md](SELECTION.md) records the component choices and overlap decisions. [AUDIT.md](AUDIT.md) records the skill-tune findings, applied changes, and independent verification. [sources.json](sources.json) pins source commits and file hashes.

The source methods were selected by inspection. [Evaluation results](evals/RESULTS.md) state what has actually been tested. They do not establish a general ranking of either source pack.

## Checks

```sh
python3 scripts/validate_pack.py
```

This checks package structure, links, declared components, source metadata, and the pack version. Agent tasks and helper behavior are checked separately. The check does not authorize a release or enforce a GitHub gate.

The [check contract](evals/CONTEXT.md) names the commands, inputs, outputs, and limits. When file paths change, rebuild the generated index with `python3 scripts/rebuild_map.py --write` before checking the pack.

## Credits

This repo adapts selected components from these projects.

- [pstack](https://github.com/cursor/plugins/tree/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack) by Lauren Tan. [MIT license](skills/ai-engineering/licenses/pstack.txt).
- [tstack](https://github.com/t3dotgg/tstack) by Theo Browne. [MIT license](skills/ai-engineering/licenses/tstack.txt).

The [source notices](skills/ai-engineering/NOTICE.md) retain both credits. [sources.json](sources.json) records the pinned source versions and original file hashes.
