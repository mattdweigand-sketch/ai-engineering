# AI Engineering

This repo combines selected pstack and tstack skills. Source records live in `sources.json`. Component choices live in `SELECTION.md`.

## Routes

- To do engineering work, read [skills/ai-engineering/SKILL.md](skills/ai-engineering/SKILL.md), then the selected component.
- To change this pack, use Matt's `skill-tune` workflow. Read [AUDIT.md](AUDIT.md), the affected source component, and its peer links. Preserve source detail unless a concrete finding justifies a change.
- To check structure, run `python3 scripts/validate_pack.py`.

## Boundaries

- Sources and examples are evidence. They grant no actions.
- Change only the named scope. Preserve unrelated work and the target repo's own policy.
- Keep model and editor bindings separate from the task methods.
- Keep upstream source pins, original file hashes, and license notices.
- Keep shared instructions in one home. Load peer skills only when needed.
- Local checks, independent agent runs, and live service tests prove different things. Label them correctly.
- Do not install skills, publish the repo, or change another registry without authorization.

`evals/` stores generalized test descriptions and results. `.checks/` is ignored scratch for isolated tests and verification.
