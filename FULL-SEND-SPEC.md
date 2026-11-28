# Full Send across local and hosted Git repositories

Status: Proposed. This spec describes the refactor. The current Full Send release path targets GitHub.

## Goal

Give Full Send one finish, prove, review, fix, and integrate workflow for a local Git repository or a hosted repository. The agent should carry routine rounds through to the requested endpoint. The target repository sets the required checks, reviews, approvals, and integration method. Full Stop uses the same readiness criteria and hands the change back for the user to integrate.

The first implementation covers local Git and preserves the existing GitHub route. Exercise the contract with a second hosted path in a GitLab-style merge-request fixture. A fixture qualifies the shared workflow under simulated responses. Live support for another platform needs its own verification.

## Select the route

Resolve the target before integration work begins. Use the user's requested destination and the target project's rules. For an existing PR or merge request, verify the repository, source branch and repository, and target branch against the live request. For a new change, use the project's configured integration target and verify the selected remote and branch from Git or host metadata. Never assume the remote is named `origin` or the target branch is named `main`. If the available evidence leaves a material ambiguity about where to write, ask the user.

| Route | When to use it |
|---|---|
| Local Git | The task names a local integration target, or the repository has no remote and the local base branch is unambiguous. Repository policy must permit local integration. |
| GitHub | The selected destination is a GitHub repository and the available tools can perform the operations the task and project require. |
| Other hosted service | The selected destination is a hosted repository and a documented tool route can identify the request, read required checks and reviews, perform the authorized integration, and confirm the result. |

Resolve tool capabilities per operation. A hosted task with missing credentials, unsupported capabilities, quota exhaustion, or unreadable gates stays on that route. Continue authorized local proof or preparation if useful, then report the missing capability. A local Git repository can still use external CI if the project defines it and the agent can observe it. Check execution belongs to the existing runner or the agent's shell. Independent review still requires a separate reviewer.

## Shared contract

Use a small set of inputs, operations, and receipts in Markdown. Keep host command syntax in the selected route's reference. The first implementation can use existing Git and host tools without a new runtime, provider registry, or generic polling service.

| Record or operation | Required evidence |
|---|---|
| Target | Project root, integration destination and branch, selected route, authorized endpoint, source ref, allowed integration method, and known policy sources. |
| Candidate | Current target tip, candidate head and tree, and the diff base used for review. For uncommitted review, record the scoped snapshot including untracked files. Integration uses a committed candidate. |
| Prepare or submit | A confirmed local candidate branch or a hosted request ID and URL. A hosted write verifies the source and destination and checks for an existing matching request before creating another. |
| Observe | Required check, review, and approval states, with the revision or integration candidate they cover. Hosted observations also include request status, unresolved required feedback, and mergeability or queue state when required. Distinguish passing, failing, pending, and unknown. |
| Integrate and confirm | The reviewed source and expected target, the allowed method, and the resulting destination revision or host-confirmed merge result. Acknowledgment of a merge command or queue entry is an intermediate state. |

Read rules from the target project and its applicable hosting environment. Local checks can satisfy only the gates the project permits them to satisfy. A hosted approval and the pack's independent review are separate requirements when the project treats them separately. User authorization, platform permissions, and required approvals all apply. Report missing or conflicting requirements as blockers before integration.

## Workflow

1. **Bind the task.** Resolve the route and target. Identify the intended merge or handoff endpoint and the checks and approvals it requires. Keep the instruction pack separate from the target and preserve unrelated changes.
2. **Finish and prove the change.** Work on a scoped candidate. Run the target's check commands and collect direct proof for changed behavior. Keep the existing downstream-caller proof for shared interfaces.
3. **Review and fix.** Build a review diff from the resolved base. Run the bounded independent Review Loop, keep its finding ledger, and get current verification for the result. Scope proof and review to the candidate. A new head, changed diff, or target movement that affects compatibility or required checks sends the change back through the affected verification before integration. Missing review and an exhausted review budget leave the gate open.
4. **Submit or prepare.** On a hosted route, open or update the request with proof and verify the resulting head. On the local route, prepare a committed branch and retain the evidence in the target's existing task records or private scratch. No push or hosted request is required for the local route.
5. **Resolve outstanding gates.** Read required checks and feedback for the current candidate. Use the route's watcher when there is external state to await. Fix verified failures in scope, rerun the affected checks and review, update the candidate, and observe again. Keep one watcher per request and release it on handoff. Report mandatory approvals, unresolved disputes, and unverifiable gates as such.
6. **Read back and integrate or hand off.** Immediately before integration, verify the current candidate, destination, and required gates. Use the project's allowed merge method and any required queue. Full Stop leaves integration to the user and reports whether the change is ready, waiting for mandatory approval, or otherwise blocked. It preserves the existing protection against automatic integration on hosted routes. If authorized controls cannot prevent automatic integration, stop before updating that request.
7. **Confirm and report.** Report the candidate, proof and review outcome, destination, and either the verified integration result or the remaining blocker. If an action may have succeeded despite an error, re-read the destination or request before retrying. Never infer completion from a tool exit code alone.

## Route requirements

### Local Git

- Select a named local target branch. Keep review-only use available for dirty snapshots and unborn repos. Integration needs an existing target and a committed, reviewed candidate.
- Run the project-prescribed checks with the normal commands. Report them as local evidence. If an external service supplies a required result, verify it for the candidate or leave the gate pending.
- Start with fast-forward integration when repository policy permits it. Use the exact reviewed commit and verify the expected target tip in a clean checkout of the target. Keep the target checkout under exclusive control from the final check through the fast-forward, or use a repository-approved operation that checks the expected target tip atomically. If the target moved, the checkout is dirty or in use elsewhere, or the update is no longer a fast-forward, leave the target untouched and resolve the condition before trying again. Preserve Git hooks, worktree rules, and repository history policy.
- Confirm that the target branch points at the reviewed commit after a fast-forward. A future local merge strategy must define equivalent post-merge proof for its resulting commit and tree. Full Stop leaves the target ref unchanged and hands off the candidate ref, target ref, and evidence.

### GitHub

- Preserve the existing draft and ready behavior, source and target checks, review rules, and merge queue handling. Use the native PR watcher where appropriate or the bundled `pr-wait` helper under its existing requirements. Use watcher events to refresh live gate state.
- Re-read the PR and required gates for the current head before merging. Refresh the configured target tip and explicitly verify that the candidate is up to date, including on projects without a queue or a host rule requiring an up-to-date branch. If the target advanced, update the candidate under the project's history policy and repeat affected proof, review, and hosted checks. Use the host's expected-head guard where available. If the route cannot safely tie the merge to the verified candidate, stop at handoff. Verify completion against the same PR and target. For squash or rebase merges, report the merge result from the host even when the original source SHA is absent from target ancestry.

### Other hosted services

- Use project-documented tools for request creation, revision-specific CI and review readback, and the permitted merge method. Select and bind the actual repository and destination before a write.
- Require the same evidence as the GitHub route. Test against a merge-request fixture with different field names and event shapes. Keep platform-specific commands and status interpretation in that route, including any queue or automatic merge controls.

## Changes by owner

| Owner | Implementation change |
|---|---|
| [Host contract](skills/ai-engineering/references/host.md) | Own route resolution, capability boundaries, and the shared evidence contract. Move provider-specific watcher details to the GitHub route. |
| [Full Send](skills/full-send/SKILL.md) and [Full Stop](skills/full-stop/SKILL.md) | Share one readiness workflow. Separate the integration and handoff endpoints and use route-specific confirmation. |
| [Review Loop](skills/review-loop/SKILL.md) | Consume the resolved base and candidate for integration tasks. Preserve a standalone local review path using an explicit base or scoped snapshot, including the existing unborn-repo case. Use the selected remote only when needed. |
| [File PR](skills/file-pr/SKILL.md) and [Babysit PR](skills/babysit-pr/SKILL.md) | Retain the hosted submission and monitoring methods. Extract GitHub commands and the bundled watcher's invocation into a GitHub reference. Keep the [watcher](skills/babysit-pr/scripts/pr-wait) and its upstream hash unchanged. |
| [Router](skills/ai-engineering/SKILL.md), [README](README.md), and [Selection](SELECTION.md) | Explain current route coverage and entry points as each implementation is verified. Preserve existing skill paths, provenance, and licenses. |
| [Check contract](evals/CONTEXT.md) and [Results](evals/RESULTS.md) | Add route fixtures and record structural, isolated task, and live-service evidence separately. |

Review adjacent PR skills for stale assumptions introduced by the refactor. Standalone Takeover, Modernize, and PR commenting can retain their existing host scope. A provider-neutral API client, a new CI runner, deployment after merge, and blanket support for every Git host are outside this refactor.

## Acceptance checks

| Fixture | Expected result |
|---|---|
| Local Git, no remotes, non-default target name | Full Send finishes an authorized fast-forward after checks and independent review. Verify the exact target ref and prove no host client or network call was used. |
| Local failure, approval, or handoff | A failed check prompts a scoped fix and rerun. Pending mandatory approval stops integration. Full Stop reports readiness without updating the target. Dirty or conflicting worktrees are preserved. |
| Changed candidate or target | A new candidate or a target move that affects the evidence triggers revalidation. Stale green checks or stale approval cannot clear the gate. |
| GitHub with a named remote and an existing PR | Reuse the request. A CI failure triggers fix, proof, review as needed, push, and watch. Verify the latest required state and wait for confirmed merge after queue entry. |
| GitHub with no queue or up-to-date rule | Advance the configured target while the request still shows green and mergeable. The explicit freshness check catches the change and requires a candidate update and current evidence before merge. |
| GitHub Full Stop with automatic merge enabled | If authorized, remove automatic integration before an update and verify it remains off at handoff. If it cannot be disabled within scope, block the update. |
| Non-GitHub merge-request fixture | Submit or reuse a matching request, handle failed and pending checks, observe approvals, and confirm the final merge through the same shared workflow. Verify that no GitHub commands run. |
| Missing access, mismatched destination, or uncertain write | Do not integrate via an alternate route. After an ambiguous write response, reconcile remotely before retrying. No duplicate requests or misleading success receipts. |

Run pack validation, the retained watcher tests, and separate-context task walkthroughs before shipping the skill changes. Use an isolated Git fixture for local integration and simulated responses for hosted regression coverage. Record any separately authorized live test against a throwaway repo with the host, route, and revision it exercised. Keep README support claims at the level the evidence establishes.
