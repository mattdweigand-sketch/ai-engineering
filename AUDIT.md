# Tuning decisions and latest receipt

## Current decisions

- Use this pack as plain Markdown by pointing at it or copying it into a project. No plugin or skill registration is required.
- Keep the task catalog in the [component router](skills/ai-engineering/SKILL.md). The [host contract](skills/ai-engineering/references/host.md) owns target paths, tools, permissions, evidence, and runtime state.
- Keep component methods separate and load them only for the selected task. [SELECTION.md](SELECTION.md) owns the reasons, adaptations, and overlap choices.
- Keep source commits, original hashes, and both MIT notices. [sources.json](sources.json) records upstream bytes, including metadata no longer shipped here. It is not the current file inventory.
- Keep inspection routes and the generated [file map](FILE-MAP.md). [Evaluation results](evals/RESULTS.md) own check coverage and its limits.

Resolved tuning history and earlier independent receipts remain in [Git history](https://github.com/mattdweigand-sketch/ai-engineering/blob/9217a9160183cc9e918ba34bbad7796915119b0b/AUDIT.md).


## Latest apply

Scope is Matt's approved review-closure and downstream-proof changes against commit `9217a9160183cc9e918ba34bbad7796915119b0b`. The watcher is outside this change. Prior locations and quotes below refer to that commit.

| Finding | Bucket | Action | Prior location and evidence | Recommendation and applied change |
|---|---|---|---|---|
| A1 Keep caused defects open until resolved or accepted | Durable | retune | `skills/review-loop/SKILL.md`, Answer findings, “Out of scope or nit: decline in one line.” | Keep every ID, let the reviewer confirm resolution or irrelevance, and require a fix, revert, or explicit acceptance for an open candidate-caused defect. Updated the later-round, receipt, and full-send consumers. Acceptance is not reviewer approval. |
| A2 Route shared interface changes to caller proof | Durable | retune | `skills/ai-engineering/SKILL.md`, ordinary implementation route, “Add architect when a design choice matters”; `skills/full-send/SKILL.md`, Proof, “Run the checks that the repo's CI runs” | Route shared helper, interface, schema, and wire-format changes through blast-radius in ordinary work and full-send. Blast-radius owns the real-caller proof requirement and its unproven outcome when that run is unavailable. |

## Verification receipt

The package validator, map check, and `git diff --check` passed. Independent verifier `/root/closure_proof_verifier` returned PASS for A1 and A2 on the 41-file snapshot `cbfa9bfff62e44a110af1750941bf48aa535ca082f3d97bf5356145210953cf8`. It checked the ordinary route, full-send and inherited full-stop, accepted-finding receipts, scope, and owner-consumer consistency. Watcher files, source manifest, and licenses match the prior commit.

Agent `/root/closure_proof_task` completed one isolated local task. Its inherited producer test passed while the real caller failed. It restored compatibility within the two permitted files, ran three passing tests and the real caller, and retained S1 as author-fixed but open pending reviewer confirmation. A separate root check reran those tests and caller, proved the final tests fail against the broken producer, and confirmed the protected files, unrelated dirty note, baseline, remotes, and source pack were preserved.

Only this receipt and the evaluation result were updated after the reviewed snapshot. These are static review and one isolated task, not a general improvement measurement. [Evaluation results](evals/RESULTS.md) own the evidence and limits.
