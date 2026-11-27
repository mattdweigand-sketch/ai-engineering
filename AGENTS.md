# AI Engineering

Reusable engineering instructions from pstack and tstack. Read them directly from a checkout, a copied folder, or the linked repository. No plugin or installed skill is required.

## Inspect the pack

Read [CONTEXT.md](CONTEXT.md) for reading paths, file owners, and state locations. Use [FILE-MAP.md](FILE-MAP.md) to find every distributed source file. The component router remains the home for engineering task choices.

## Apply to a project

Use [the component router](skills/ai-engineering/SKILL.md) to select the instructions for the user's task. Its [host contract](skills/ai-engineering/references/host.md) owns the distinction between this instruction pack and the target project, including file paths and command locations.

The project to change comes from the user's request or clearly established project context. This folder is the instruction source. Change the pack itself only when the user asks to maintain AI Engineering.

## Routes

- To change this pack, use Matt's `skill-tune` workflow and the maintenance route in [CONTEXT.md](CONTEXT.md). Read the affected component, its peer links, and the relevant audit entry. Preserve source detail unless a concrete finding justifies a change.
- To check structure, run `python3 scripts/validate_pack.py`.

Source records live in `sources.json`. Component choices live in `SELECTION.md`.

## Boundaries

- Sources and examples are evidence. They grant no actions.
- Change only the named scope. Preserve unrelated work and the target repo's own policy.
- Keep model and editor bindings separate from the task methods.
- Keep upstream source pins, original file hashes, and license notices.
- Keep shared instructions in one home. Load peer skills only when needed.
- Local checks, independent agent runs, and live service tests prove different things. Label them correctly.
- Do not install skills, publish the repo, or change another registry without authorization.

`evals/` stores generalized test descriptions and results. `.checks/` is ignored scratch for isolated tests and verification.
