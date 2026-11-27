# Skill-tune audit and apply receipt

## Scope

Apply mode. Rebuild `ai-engineering` from selected pstack and tstack components. The two original clones remain read-only. No installation, registry export, external message, or remote publication is included.

The source pins and original file hashes are in `sources.json`. The selected source directories were copied fresh. Component edits below resolve concrete prompt debt. No application workflow or previous draft was used as a component source.

## Findings

### F1 Remove fixed model and editor bindings

- Bucket is Perishable.
- Action is retune.
- Location is pstack `skills/arena/SKILL.md`, Phase A step 3 and Phase C.
- Evidence is `~/.cursor/rules/pstack-models.mdc` and `claude-fable-5-2-high`.
- Recommendation is to retain the comparison phases and resolve reviewers through the current host and target configuration.
- Applied in `skills/arena/SKILL.md`, `skills/interrogate/SKILL.md`, and the shared host contract. Missing named reviewers are disclosed rather than replaced silently.

### F2 Preserve the real testing grant

- Bucket is Durable.
- Action is retune.
- Location is tstack `skills/full-send/SKILL.md`, Testing permission, and `skills/full-stop/SKILL.md`, opening section.
- Evidence is `this request replaces that rule for this task`.
- Recommendation is to retain the complete-work endpoints while using actual user authorization and target rules for test methods and writes.
- Applied in full-send, full-stop, and the shared host contract.

### F3 Preserve required human review

- Bucket is Durable.
- Action is retune.
- Location is tstack `skills/full-send/SKILL.md`, Merge gate.
- Evidence is `You can ignore automated reviews` followed by `high confidence`.
- Recommendation is to assess bot findings while preserving any target-required human decision.
- Applied in full-send and babysit-pr. Watcher success is not release authority.

### F4 Bound the council loop

- Bucket is Duplicate.
- Action is shorten.
- Location is tstack `skills/council/SKILL.md`, final review loop.
- Evidence is `Continue this process until all delegates are satisfied`.
- Recommendation is to share the sol-loop round budget and stable finding ledger, and to keep review-only councils read-only.
- Applied in council through a link to review-loop. One full panel pass counts as one round.

### F5 Narrow the full-stop trigger

- Bucket is Perishable.
- Action is retune.
- Location is tstack `skills/full-stop/SKILL.md`, description.
- Evidence is `even as a closing "Full stop." that reads like emphasis`.
- Recommendation is to activate the PR workflow only when that is the requested meaning.
- Applied in full-stop metadata and opening instructions.

### F6 Leave reply style to its owner

- Bucket is Perishable.
- Action is stay stock.
- Location is tstack `skills/leaving-pr-comments/SKILL.md`, attribution format.
- Evidence is `The context line must start with the robot emoji`.
- Recommendation is to preserve evidence, privacy, and verified identity while following the user's and target repo's comment format.
- Applied in leaving-pr-comments. Formatting does not grant posting authority.

### F7 Limit vendor-specific watcher claims

- Bucket is Durable.
- Action is retune.
- Location is tstack `skills/babysit-pr/SKILL.md`, Waiting and Reviews, and `scripts/pr-wait`, GATING_BOTS.
- Evidence is `Greptile or Macroscope reviewed the head` and `never hold a merge for it` about CodeRabbit.
- Recommendation is to retain the event watcher as an optional tool, use general CI mode where suitable, and evaluate required review against the target's policy.
- Applied in babysit-pr and the host contract. The watcher code remains byte-for-byte upstream. Its bot assumptions and state location are disclosed.

### F8 Preserve reusable task methods

- Bucket is Durable.
- Action is keep.
- Location is pstack architect, tdd, blast-radius, benchmark-checklist, how, why, interrogate, arena, and the five selected principles.
- Evidence is `Write the failing test first` in tdd and `Prove the one fact` in blast-radius.
- Recommendation is to keep the specific methods and conditional load paths, changing only missing dependencies or host assumptions.
- Applied by retaining separate component folders and their detailed procedures. The original source hashes remain in the manifest.

### F9 Keep a single correction-loop owner

- Bucket is Duplicate.
- Action is retune.
- Location is tstack `skills/sol-loop/SKILL.md`, Budget and Answer findings, and pstack `skills/interrogate/SKILL.md`, Verify.
- Evidence is `Default: 3 rounds total` and `A finding survives only when a run proves it`.
- Recommendation is to retain the bounded loop as review-loop, reuse reproduction methods, allow a proven static trace when execution is impractical, and keep adversarial fan-out as a separate requested capability.
- Applied in review-loop. Rare consequential failures cannot be dismissed by a blanket nit rule. A changed candidate needs current verification.

### F10 Pin the retained sources

- Bucket is Reference.
- Action is add provenance.
- Location is all selected source files and both LICENSE files.
- Evidence is the two source commit IDs and SHA-256 values in `sources.json`.
- Recommendation is to retain source paths, original hashes, and both license notices with the collection.
- Applied in sources.json, SELECTION.md, and the portable notices.

### V1 Keep review current after rule changes

- Bucket is Duplicate.
- Action is retune.
- Location is the first applied `skills/review-loop/SKILL.md`, Budget.
- Evidence is `comment, doc, or format-only fixes need no new round`.
- Recommendation is to require current-candidate verification of whether an edit changes behavior or task rules. A Markdown file can carry permissions or release policy.
- The first correction distinguished a full audit from focused verification, but left behavior-only wording in later scope, follow-up, agreement, and handoff steps. A second independent pass found that incomplete correction.
- The complete correction defines the candidate to include instructions, configuration, and task rules. Follow-up scope, agreement, and the receipt all name the current candidate. Required verification still counts toward the budget.

### V2 Carry unresolved findings across pushes

- Bucket is Durable.
- Action is retune.
- Location is the first applied `skills/babysit-pr/SKILL.md`, Reviews.
- Evidence is `Only act on checks and comments newer than the latest push`.
- Recommendation is to read current-head checks while rechecking unresolved earlier findings until evidence shows them fixed or stale.
- Applied in babysit-pr. An unrelated push cannot close a finding.

## Validation and independent verification

- The package validator and canonical skill metadata checks passed for all 23 skills.
- Eight synthetic watcher decision tests passed. The bundled watcher remains byte-for-byte upstream.
- The independent local bug-fix task passed. Its new regression fails on the original source and passes on the fix. The unrelated file and Git history were preserved.
- The independent read-only review found the seeded authorization regression with an executable check. Its checkout stayed unchanged.
- The first independent skill-tune verifier, `/root/fresh_pack_verifier`, returned FAIL on V1 and V2. F1, F2, F4, F5, F6, F8, and F10 passed. F3 retained the human gate but needed V2, F7 was partial pending V2, and F9 needed V1.
- A second independent pass, `/root/fresh_pack_final_verifier`, passed F1-F8, F10, and V2. It held F9 and V1 for the remaining behavior-only scope and clearance chain.
- That chain is corrected throughout review-loop, including the handoff receipt. A fresh pass by `/root/fresh_pack_final_verifier` returned PASS for F1-F10, V1, and V2. It found no remaining failure in the affected contracts.

### Final independent receipt

Verifier `/root/fresh_pack_final_verifier` authored none of the pack. The reviewed 56-file snapshot, excluding `.git/` and `.checks/`, was `ad88051836f20a0cb2024341b668138226c906a6135329da8d380f8da04289bf`. At that rebuild handoff, only this receipt and the evaluation status were appended after verification. Later changes have their own scope and verification below.

| Findings | Final disposition |
|---|---|
| F1, F2, F3, F4, F5 | PASS |
| F6, F7, F8, F9, F10 | PASS |
| V1, V2 | PASS |

The verifier reran the package validator and independently checked the corrected review-loop retention figure. It transparently reused prior verified hashes, licenses, source pins, and unchanged-component evidence. No verified model version was exposed. Live service and installation limits remain as recorded in the evaluation results.

Detailed evidence and test limits are in [evals/RESULTS.md](evals/RESULTS.md).

Every replaced and created path will be listed in [CHANGES.md](CHANGES.md).

## Portable instruction use

Apply mode for the requested copy-or-point interface. No plugin is created, no global configuration changes, and no actual project adopts these instructions during this change. The isolated checks use disposable projects under `.checks/`.

### U1 Bind instructions to the intended project

- Bucket is Durable.
- Action is retune.
- Location is the prior root `AGENTS.md`, Routes, and the prior router opening.
- Evidence is `To do engineering work, read` the router and `Read the host contract and the target repo's instructions` without defining source and target locations.
- Recommendation is to give the instruction pack and target project distinct roles, identify the target before writing, and bind project commands to that target.
- Applied in AGENTS.md, the component router, and the host contract. The host contract owns detailed path and working-directory rules.

### U2 Make plain-file use explicit

- Bucket is Perishable.
- Action is retune.
- Location is the prior README component usage.
- Evidence is `Examples include` followed by `$architect`, `$tdd`, and other registered-skill shortcuts.
- Recommendation is to provide direct Markdown entry paths and prompts that work without plugin setup or skill registration.
- Applied in README.md and the router opening. The 22 source components are unchanged.

### U3 Document the complete copy boundary

- Bucket is Reference.
- Action is retune.
- Location is the prior README portability guidance.
- Evidence is `The portable unit is the whole skills/ collection` with no project entry prompt.
- Recommendation is to describe pointing at the GitHub or local entry, copying the source tree with peer links and notices intact, and adding an optional pointer to existing project guidance.
- Applied in README.md. Git metadata, private check scratch, and caches are excluded from a local copy.

### Portability verification

The package validator and whitespace check passed after these edits. Independent verifier `/root/portable_pack_verifier`, which authored none of the pack, returned PASS for U1, U2, and U3. It found no remaining owner-consumer conflict or stale sibling statement.

Both plain-file task checks passed. One used a separate instruction folder and one used a copy nested inside the project. Each new regression failed before the fix and passed after it. Only the four permitted fixture code and test files changed. Existing project guidance, unrelated notes, both instruction copies, and the source pack were unchanged during verification. No registration, installation, slash command, plugin, commit, or remote action was used in those tasks.

The verifier's checked tracked-file snapshot was `9817ec90bf12e537aab4bfa4d7ca9b45e2d5fb8a7cace21d7dfd61b40bac80a3`, based on sorted paths, modes, and bytes. Only this receipt and the evaluation result were appended afterward. Detailed evidence and limits are in [evals/RESULTS.md](evals/RESULTS.md).
