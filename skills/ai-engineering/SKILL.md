---
name: ai-engineering
description: Choose and combine the pack's design, testing, review, and pull request skills for a scoped engineering task. Use when the user asks for AI Engineering or wants a complete engineering workflow. Use a specific component directly for a narrow task.
---

# AI Engineering

Read the [host contract](references/host.md) and the target repo's instructions. Identify the target project, requested result, and stopping point, then read only the components needed. These are ordinary Markdown instructions. Follow their file links directly without requiring registered skill names or slash commands.

| Need | Component |
|---|---|
| Find workspace, build, test, or lint commands when guidance is missing | [repo-discovery](../repo-discovery/SKILL.md) |
| Audit a bloated or over-patched codebase for first-principles simplification | [deslop](../deslop/SKILL.md) |
| Shape types, state, or interfaces before code | [architect](../architect/SKILL.md) |
| Compare competing implementations or designs | [arena](../arena/SKILL.md) |
| Explain runtime behavior | [how](../how/SKILL.md) |
| Explain a past decision from its record | [why](../why/SKILL.md) |
| Reproduce and fix a bug with a focused check | [tdd](../tdd/SKILL.md) |
| Prove downstream compatibility | [blast-radius](../blast-radius/SKILL.md) |
| Check a measured performance claim | [benchmark-checklist](../benchmark-checklist/SKILL.md) |
| Run an adversarial review with proven failures | [interrogate](../interrogate/SKILL.md) |
| Review, fix, and verify within a round budget | [review-loop](../review-loop/SKILL.md) |
| Request several review perspectives | [council](../council/SKILL.md) |
| Open or update a hosted change request | [file-pr](../file-pr/SKILL.md) |
| Follow CI and review feedback | [babysit-pr](../babysit-pr/SKILL.md) |
| Catch up on a stale thread, branch, or PR when asked to catch up | [catch-up](../catch-up/SKILL.md) |
| Finish another branch or PR | [takeover](../takeover/SKILL.md) |
| Reassess and update an old PR | [modernize](../modernize/SKILL.md) |
| Carry an authorized local or hosted change through merge | [full-send](../full-send/SKILL.md) |
| Prepare a local or hosted change for the user to merge | [full-stop](../full-stop/SKILL.md) |
| Format a reply the user authorized | [leaving-pr-comments](../leaving-pr-comments/SKILL.md) |

For ordinary scoped implementation, use the target's development path. When its guidance is missing or incomplete, first use [repo-discovery](../repo-discovery/SKILL.md) to find the relevant commands. Add architect when a design choice matters, tdd when a cheap regression path exists, and review-loop when independent review is requested or required. Use full-send or full-stop only when that endpoint is in the request. Hosted writes require the user's authorized endpoint and the target's permission.

For changes to shared helpers, public interfaces, schemas, or wire formats, use [blast-radius](../blast-radius/SKILL.md) and its downstream caller proof before declaring compatibility verified.

Read-only questions and reviews remain read-only. A deslop, council, or interrogate report does not itself authorize fixes. A multi-model comparison and an adversarial reproduction answer different questions. Neither requires running the other first.

For verification, use [Prove It Works](../principle-prove-it-works/SKILL.md) and [Test Behavior, Not Implementation](../principle-test-behavior-not-implementation/SKILL.md) when their subject is relevant. The other supporting principles are linked from arena. Do not load a whole principle catalogue for every task.
