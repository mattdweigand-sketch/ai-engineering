# Repository context

This is an instruction library. Engineering methods stay in their existing skill folders. This map helps a reader find the right owner without loading the whole repo.

## Reading paths

| Question or task | Read next | Skip |
|---|---|---|
| Which method fits my engineering task? | [Component router](skills/ai-engineering/SKILL.md), then its selected component | Audit history and unrelated components |
| Where is a file? | [File map](FILE-MAP.md) | Source contents until a path is selected |
| Why was a component kept or changed? | [Selection](SELECTION.md) | Execution records |
| Which upstream version and bytes were used? | [Source manifest](sources.json), then [notices](skills/ai-engineering/NOTICE.md) if needed | Task procedures |
| What is checked and what remains unknown? | [Current evidence](evals/RESULTS.md) | Detailed history unless its claim matters |
| How do I run or extend the checks? | [Check contract](evals/CONTEXT.md) | Production systems and unrelated fixtures |
| What rules govern the target project and tools? | [Host contract](skills/ai-engineering/references/host.md) | Other components until the task needs them |
| What changed in a tuning pass? | The relevant finding in [Audit](AUDIT.md), then its named files | Unrelated passes |

## File owners

| Location | Owns |
|---|---|
| [AGENTS.md](AGENTS.md) | Entry routes and essential pack boundaries |
| [README.md](README.md) | Copy-or-point usage prompts |
| [skills/ai-engineering/SKILL.md](skills/ai-engineering/SKILL.md) | Engineering task selection |
| `skills/<component>/SKILL.md` | That component's method and peer dependencies |
| [Host contract](skills/ai-engineering/references/host.md) | Target binding, tools, permissions, evidence, and runtime state |
| [sources.json](sources.json) | Pinned upstream commits and original file hashes |
| [SELECTION.md](SELECTION.md) | Selection reasons, adaptations, and source-line preservation |
| [evals/CONTEXT.md](evals/CONTEXT.md) | Check inputs, process, outputs, and review needs |
| [evals/RESULTS.md](evals/RESULTS.md) | Maintained coverage and observed evaluation results |
| [AUDIT.md](AUDIT.md) | Tuning findings, their dispositions, and independent receipts |
| [CHANGES.md](CHANGES.md) | Authored path-change history |
| `scripts/` | Deterministic pack checks and file-map generation |
| [FILE-MAP.md](FILE-MAP.md) | Generated filenames and links only |

## State

Instruction files define methods. Their presence does not mean a method has been tested or a task approved. Current check coverage has one home in [evals/RESULTS.md](evals/RESULTS.md). Audit receipts describe the versions they actually reviewed.

Project run records use the target's state location under the [host contract](skills/ai-engineering/references/host.md). Pack-check scratch lives under ignored `.checks/`. It is not distributed. Do not start a run from an old scratch file merely because it exists.

The generated map reads root Markdown and JSON files, `.gitignore`, and the `skills/`, `scripts/`, and `evals/` source trees. It excludes itself, hidden scratch, caches, and bytecode. It never writes coverage or approval state.

## Maintain this pack

### Inputs

Use the user's scope, current Git diff, affected owner files, and only the source or audit evidence relevant to the change. Follow the tuning rule in [AGENTS.md](AGENTS.md).

### Process

1. Update the file that owns the fact or method. Preserve component paths unless the request requires a move.
2. Update affected consumers and the relevant audit entry. Keep source metadata distinct from current validation results.
3. After a path change, run `python3 scripts/rebuild_map.py --write` from the pack root. Run the checks the [check contract](evals/CONTEXT.md) requires for the change.
4. Walk a representative task from AGENTS.md without chat history. Confirm the route, required inputs, outputs, and any actual human gate. Use the independent verifier required by skill-tune for instruction changes.

### Outputs and human check

Return the scoped change, current generated map, and evidence for the checks performed. Record audit dispositions and material limits. Use existing authorization for publication or other external actions. This map adds no approval gate.
