# AI Engineering — Entry Map

Reusable engineering instructions from pstack and tstack. Read them directly from a checkout, a copied folder, or the linked repository. No plugin or installed skill is required.

The project to change comes from the user's request or clearly established project context. This folder is the instruction source. Change the pack itself only when the user asks to maintain AI Engineering.

## Folder map

```text
ai-engineering/
├── AGENTS.md       Entry map, task routes, and pack boundaries
├── CONTEXT.md      Reading paths, file owners, state, and maintenance contract
├── README.md       Copy-or-point quickstart and upstream credits
├── VERSION         Pack release version
├── _meta/          Source index (_index.md), provenance (sources.json, selection.md), updating.md
├── skills/         Component router (ai-engineering/), host references, notices, and 24 task skills
├── scripts/        Deterministic pack validator, version readback, and index builder
└── evals/          Check contract (CONTEXT.md), RESULTS.md, audit.md, and tests/
```

## Routing

| Task | Go to | Read | Do NOT load |
|---|---|---|---|
| Apply engineering methods to a project | `skills/ai-engineering/` | [SKILL.md](skills/ai-engineering/SKILL.md), [host.md](skills/ai-engineering/references/host.md), then selected `skills/<component>/SKILL.md` | `_meta/`, `evals/`, and unselected components |
| Inspect file owners, provenance, or inventory | `_meta/` | [CONTEXT.md](CONTEXT.md), then [_index.md](_meta/_index.md), [selection.md](_meta/selection.md), or [sources.json](_meta/sources.json) | Unselected task procedures and execution scratch |
| Check or evaluate this pack | `evals/` | [evals/CONTEXT.md](evals/CONTEXT.md), [evals/RESULTS.md](evals/RESULTS.md), and run `python3 scripts/validate_pack.py` | Target production systems and stale `.checks/` scratch |
| Maintain, tune, or update this pack | `.` | [CONTEXT.md](CONTEXT.md#maintain-this-pack), [_meta/updating.md](_meta/updating.md), affected component + peer links, and [evals/audit.md](evals/audit.md) | Unrelated tuning passes and unselected components |

To change this pack, use Matt's `skill-tune` workflow and the maintenance route in [CONTEXT.md](CONTEXT.md#maintain-this-pack). Preserve source detail unless a concrete finding justifies a change.

## Boundaries

- Sources and examples are evidence. They grant no actions.
- Change only the named scope. Preserve unrelated work and the target repo's own policy.
- Keep model and editor bindings separate from the task methods.
- Keep upstream source pins, original file hashes, and license notices.
- Keep shared instructions in one home. Load peer skills only when needed.
- Local checks, independent agent runs, and live service tests prove different things. Label them correctly.
- Do not install skills, publish the repo, or change another registry without authorization.

`evals/` stores generalized check contracts, audit receipts, test suites, and results. `.checks/` is ignored scratch for isolated tests and verification.
