# Selection and overlap decisions

Source components were selected directly from the original pstack and tstack trees. These are source-based choices, not a measured claim that every selected method is best. Locally authored additions are listed separately.

## Local components

| Component | Purpose |
|---|---|
| [deslop](../skills/deslop/SKILL.md) | Read-only first-principles audit of a bloated or over-patched codebase to distill real intent and propose ruthless 2-4x simplification. |
| [repo-discovery](../skills/repo-discovery/SKILL.md) | Find workspace and build, test, and lint commands when target guidance is missing or incomplete. |

The pack's VERSION, readback helper, and update procedure are local additions. They do not replace the pinned upstream source records.

## Retained task components

| Component | Source | Why keep it | Concrete changes |
|---|---|---|---|
| [architect](../skills/architect/SKILL.md) | pstack | Keep the short interface-first design method. | Linked arena and shared host rules. |
| [arena](../skills/arena/SKILL.md) | pstack | Keep compare, cross-judge, pick, graft, and verify phases. | Removed fixed model slugs and Cursor settings; preserved missing-seat disclosure and isolated outputs. |
| [benchmark-checklist](../skills/benchmark-checklist/SKILL.md) | pstack | Keep the seven concrete measurement checks. | Used portable host discovery and removed dependencies on unselected playbooks. |
| [blast-radius](../skills/blast-radius/SKILL.md) | pstack | Keep proof of the downstream fact a change relies on. | Linked arena, required caller proof for shared interface changes, and followed the user's prose rules instead of requiring unslop. |
| [how](../skills/how/SKILL.md) | pstack | Keep code-grounded explanations. | Made optional delegation use native host capabilities. |
| [why](../skills/why/SKILL.md) | pstack | Keep historical intent grounded in commits and discussions. | Body preserved apart from the shared host pointer. |
| [interrogate](../skills/interrogate/SKILL.md) | pstack | Keep adversarial reproductions and verification of findings. | Linked arena, removed a cosmetic restatement dependency, and used available reviewer settings. |
| [tdd](../skills/tdd/SKILL.md) | pstack | Keep a cheap failing-before check and the practical-test exception. | Body preserved apart from the shared host pointer. |
| [babysit-pr](../skills/babysit-pr/SKILL.md) | tstack | Keep the real event watcher, feedback triage, restart state, and check readback. | Separated the GitHub watcher from hosted feedback triage and kept target-required reviews and permissions binding. |
| [catch-up](../skills/catch-up/SKILL.md) | tstack | Keep stale-thread relevance checks, Drop cleanup and teammate handoff, and Continue modernize plus 15-second ELI5 summary. | Bound target repo, remote, and host tools via the host contract; delegated rebase and conflict checks to modernize; kept host-specific watch and settle tools conditional; respected explicit user holds and target history policy; and required write readback with unsettled-on-failure handling. |
| [council](../skills/council/SKILL.md) | tstack | Keep requested multi-provider perspectives and visible disagreement. | Shared the bounded review-loop budget; kept read-only review separate from authorized fixes. |
| [file-pr](../skills/file-pr/SKILL.md) | tstack | Keep problem-first descriptions, existing-PR checks, proof, and privacy. | Bound source and target before submission, kept draft policy, and moved GitHub commands into its route. |
| [full-send](../skills/full-send/SKILL.md) | tstack | Keep the complete proof, review, PR, watch, and merge workflow when requested. | Removed blanket testing overrides and confidence-based gate dismissal; linked finding closure and shared-interface proof; recheck a changed candidate. |
| [full-stop](../skills/full-stop/SKILL.md) | tstack | Keep the explicit ready-but-unmerged endpoint and auto-merge checks. | Narrowed the trigger and removed inherited blanket grants. |
| [leaving-pr-comments](../skills/leaving-pr-comments/SKILL.md) | tstack | Keep verified identity, code evidence, privacy, and posting readback. | Left the comment format to the user and target repo. |
| [modernize](../skills/modernize/SKILL.md) | tstack | Keep intent review, MODERNIZE/REWORK/CLOSE choices, range-diff, and lease safety. | Followed target history rules and linked peers. |
| [review-loop](../skills/review-loop/SKILL.md) | tstack | Keep sol-loop's three-round default, ledger, scoped fixes, and focused follow-ups. | Renamed the portable loop, removed a fixed-model requirement, kept valid static traces, and separated reviewer closure from explicit acceptance of open findings. |
| [takeover](../skills/takeover/SKILL.md) | tstack | Keep scope recovery, provenance, original credit, and direct verification. | Linked peer skills and shared host rules. |

## Supporting principles

Five short pstack leaves remain intact so their owning skills can link to the actual source method. They cover minimal diffs, coherent redesign, isolated writers, direct proof, and tests of public behavior. They are conditional references, not an always-loaded checklist.

## Overlap choices

- tstack sol-loop owns the bounded fix-and-review cycle as review-loop. pstack interrogate owns adversarial attempts and rerunning claimed reproductions. Neither duplicates the other's full process.
- pstack arena compares candidate artifacts. tstack council collects review perspectives. They remain separate because their outputs differ.
- tstack full-send and full-stop share readiness checks for local and hosted Git. The host contract resolves the integration route and owns scope and permission handling.
- tstack catch-up owns triaging your own stale thread, branch, or PR into DROP (close own obsolete work, notify teammate, clean up task-started resources, settle) or CONTINUE (modernize and 15-second ELI5). modernize owns assessing and rebasing a specific old PR without closing or thread cleanup. takeover owns assuming responsibility for someone else's PR, branch, or thread with contributor credit.
- Planning, debugging, and testing remain pstack components. PR creation, catch-up, takeover, updates, and watching remain tstack components.

## Not selected

| Group | Reason |
|---|---|
| pstack persona, model setup, message-recap catch-up, video, and chat-style skills | Different work or host-specific configuration (tstack catch-up owns stale-thread triage, modernization, and cleanup). |
| pstack code-comment removal and forced prose rewrites | The user and target repo already own these choices. |
| pstack automated global-skill correction and reflection | Different scope from completing one engineering task. Matt uses skill-tune for skill changes. |
| pstack formal verification, statecharts, and verification-harness generators | Specialized capabilities with separate prerequisites. They can be assessed on a direct request. |
| pstack bot UI, worktree cleanup, and language-specific catalogues | Separate product, deletion, or language tasks. |
| The remaining standalone principles and poteto-mode playbooks | Avoid a second routing system and an always-loaded catalogue. |

## Provenance

Original file paths, commits, and SHA-256 hashes are in [sources.json](sources.json). These describe the upstream sources, including metadata no longer shipped here. [_meta/_index.md](_index.md) lists the current files. Both MIT notices travel with the collection. [evals/audit.md](../evals/audit.md) records the skill-tune changes and verification.
