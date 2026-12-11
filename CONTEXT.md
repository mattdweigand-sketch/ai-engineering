# Repository context

This is an instruction library. Engineering methods stay in their existing skill folders. This map helps a reader find the right owner without loading the whole repo.

## Reading paths

| Question or task | Read next | Skip |
|---|---|---|
| Which method fits my engineering task? | [Component router](skills/ai-engineering/SKILL.md), then its selected component | Audit history and unrelated components |
| Where is a file? | [Source index](_meta/_index.md) | Source contents until a path is selected |
| Why was a component kept or changed? | [Selection](_meta/selection.md) | Execution records |
| Which upstream version and bytes were used? | [Source manifest](_meta/sources.json), then [notices](skills/ai-engineering/NOTICE.md) if needed | Task procedures |
| What is checked and what remains unknown? | [Current evidence](evals/RESULTS.md) | Detailed history unless its claim matters |
| How do I run or extend the checks? | [Check contract](evals/CONTEXT.md) | Production systems and unrelated fixtures |
| What rules govern the target project and tools? | [Host contract](skills/ai-engineering/references/host.md) | Other components until the task needs them |
| How does a change land in a local or hosted repo? | [Full Send](skills/full-send/SKILL.md) and the [integration route](skills/ai-engineering/references/host.md#integration-route) | Other host routes |
| How do I find missing build, test, or lint commands? | [Repo discovery](skills/repo-discovery/SKILL.md) | Unrelated packages and unsupported default commands |
| Which pack release is this and how do I update it? | [VERSION](VERSION), then [Updating](_meta/updating.md) | Upstream versions unless comparing source changes |
| What changed in a tuning pass? | The relevant finding in [Audit](evals/audit.md), then its named files | Unrelated passes |

## File owners

| Location | Owns |
|---|---|
| [AGENTS.md](AGENTS.md) | Canonical folder map, entry routes, and essential pack boundaries |
| [README.md](README.md) | Copy-or-point usage prompts and upstream credits |
| [skills/ai-engineering/SKILL.md](skills/ai-engineering/SKILL.md) | Engineering task selection |
| `skills/<component>/SKILL.md` | That component's method and peer dependencies |
| [Host contract](skills/ai-engineering/references/host.md) | Target binding, tools, permissions, evidence, and runtime state |
| [_meta/sources.json](_meta/sources.json) | Pinned upstream commits, original file hashes, and local component names |
| [VERSION](VERSION) | This pack's release number |
| [_meta/updating.md](_meta/updating.md) | Checkout and copied-folder updates and release tags |
| [_meta/selection.md](_meta/selection.md) | Selection reasons and adaptations |
| [_meta/_index.md](_meta/_index.md) | Generated filenames and links only |
| [evals/CONTEXT.md](evals/CONTEXT.md) | Check inputs, process, outputs, and review needs |
| [evals/RESULTS.md](evals/RESULTS.md) | Maintained coverage and observed evaluation results |
| [evals/audit.md](evals/audit.md) | Current tuning decisions, latest findings, and verification receipt |
| `evals/tests/` | Deterministic unit tests for pack identity and retained watcher helpers |
| `scripts/` | Deterministic pack checks, version readback, and source-index generation |

## State

Instruction files define methods. Their presence does not mean a method has been tested or a task approved. Current check coverage has one home in [evals/RESULTS.md](evals/RESULTS.md). Audit receipts in [evals/audit.md](evals/audit.md) describe the versions they actually reviewed.

Project run records use the target's state location under the [host contract](skills/ai-engineering/references/host.md). Pack-check scratch lives under ignored `.checks/`. It is not distributed. Do not start a run from an old scratch file merely because it exists.

The generated index reads root Markdown and JSON files, `.gitignore`, `VERSION`, and the `_meta/`, `skills/`, `scripts/`, and `evals/` source trees. It excludes itself, hidden scratch, caches, and bytecode. It never writes coverage or approval state.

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
