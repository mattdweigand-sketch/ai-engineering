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

## Inspection structure with ICM

Apply mode for Matt's request to make the repo easily inspectable with icm-architect. This is an instruction library, not a forced stage pipeline. Existing files keep their paths. The selected methods, host rules, and source pins are unchanged.

### I1 Add an inspection reading path

- Bucket is Durable.
- Action is retune.
- Location is the prior root AGENTS.md, Routes.
- Evidence is `To change this pack` and `To check structure` as the two maintenance routes, with no inspection route.
- Recommendation is to add a small context map that locates methods, sources, checks, results, and owners without loading unrelated material.
- Applied in AGENTS.md and new CONTEXT.md. Engineering use still goes directly to the existing component router.

### I2 Keep one task catalog

- Bucket is Duplicate.
- Action is delete.
- Location is the prior README.md, Components table, and skills/ai-engineering/SKILL.md, task table.
- Evidence is `Design and compare approaches` in README and `Shape types, state, or interfaces before code` in the router.
- Recommendation is to keep task selection in the router and replace the second catalog with direct inspection links.
- Applied in README.md. No component was removed.

### I3 Generate the filename index

- Bucket is Executable.
- Action is move to script/test/schema/hook.
- Location is the repository file inventory.
- Evidence is the prior `git ls-files CONTEXT.md FILE-MAP.md` returning no paths, while CHANGES.md carried an authored creation-path list.
- Recommendation is to derive a current filename map from declared source areas and check it without treating path history as the current inventory.
- Applied in scripts/rebuild_map.py and FILE-MAP.md. The existing validator checks freshness. CHANGES.md stays an authored history record.

### I4 Put coverage before result history

- Bucket is Reference.
- Action is shorten.
- Location is evals/RESULTS.md, the prior opening and Limits section.
- Evidence is `Structure and source checks` at the top and `complete multi-round release flows remain untested` near the end.
- Recommendation is to add one compact current-coverage summary and link to retained detailed evidence and limits.
- Applied in evals/RESULTS.md. New evals/CONTEXT.md owns the check inputs, steps, outputs, and review needs.

### Inspection verification

The path plan was shown before editing. No files moved. The package validator, whitespace check, and ICM root check passed. The ICM helper checked the root entry and context map, with zero pipeline stages. The package validator also checks the evaluation contract's four required sections.

Six isolated index checks passed. They cover read-only checking from another working directory, newly added and removed paths, private scratch and cache exclusion, a missing map that is not repaired by check mode, and rejection of a linked source path. The same map matched in a source copy without Git metadata. The 22 source components, router, host contract, source pins, and notices are unchanged.

Independent verifier `/root/icm_inspection_verifier`, which authored none of the changes, returned PASS for I1-I4. It found no remaining owner-consumer conflict or stale sibling statement. The context map complements the task router and introduces no pipeline or approval gate.

The verifier walked the entry routes to bounded review, selection and source bytes, current evidence, and map maintenance. Each available route located its owner within AGENTS.md and two further reads. Its initial exploratory branch used CONTEXT.md before the task router, and additional component and host reads supplied the review evidence. That is navigation evidence, not execution of every engineering method.

Read-only verification independently passed the package validator, map check from another working directory, whitespace check, and ICM root helper. An independent inventory matched all 59 indexed source paths. The frozen 60-file snapshot was `39b016e2e20a8cfb1ff1405f8c2cbcbe93becc4092b7beef0c318aadab0d4c81`. This receipt and the result summary were recorded afterward. The verifier read the six earlier synthetic-check results without rerunning scratch-writing tests.

Changed paths are listed in CHANGES.md. Current coverage and limits remain in [evals/RESULTS.md](evals/RESULTS.md).
