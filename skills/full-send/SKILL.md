---
name: full-send
description: Carry a scoped engineering change through proof, review, and authorized integration in a local or hosted Git repository when the user clearly requests full send.
---

# Full Send

Read the [host contract](../ai-engineering/references/host.md) before using this component.

Use Full Send when the user clearly asks for it or asks to take a scoped change through integration. Resolve the route and authorized endpoint under the host contract. A clear request to merge includes the necessary scoped steps when project policy permits them. Reuse authorization already given for the task. Required approvals, testing permissions, production actions, and branch history rules still apply.

## Steps

1. **Bind the target.** Resolve the source, target branch, route, and required checks, reviews, and approvals. For a hosted request, check for an existing matching request and read its current state.
2. **Finish and prove the change.** Start from the correct project branch. If on the integration branch, first move the scoped work to a candidate branch without disturbing unrelated changes. Update against the current target as required. Make the smallest change that works and get proof for the candidate.
3. **Review and fix.** Use [Review Loop](../review-loop/SKILL.md) with the resolved target tip, diff base, and candidate. Make a scoped candidate commit before integration and obtain review covering that commit. Fix verified findings within the loop budget.
4. **Prepare or submit.** On the [local route](../ai-engineering/references/local-git.md), keep the candidate on its branch and record the proof. On a hosted route, use [File PR](../file-pr/SKILL.md) to open or update the request and verify its head. For Full Stop, apply its automatic-integration controls before work on an existing request and before each hosted update.
5. **Resolve remaining gates.** Use [Babysit PR](../babysit-pr/SKILL.md) for hosted CI and review. For external checks on a local route, use the project's documented runner and status tool. Verify new failures before changing the candidate. Rerun affected proof and obtain current review before a scoped push or integration. Stay with actionable or pending results until the gate clears or a real blocker needs the user. Release owned watches on handoff.
6. **Read back and integrate.** Apply the merge gate below. Route the authorized integration through local Git, the [GitHub route](../ai-engineering/references/github.md), or the target's documented hosted tool. [Full Stop](../full-stop/SKILL.md) replaces integration with a handoff.
7. **Confirm and report.** Verify the exact resulting destination. Give the user the branch or request link, resulting revision, proof, reviewer outcome, and material decisions. If blocked, report the candidate, remaining gate, and next required action.

## Proof

Proof is evidence you observed yourself in this session: command output, a
reproduction, a screenshot. Use the most direct proof the change allows:

- Reproduce the original failure, apply the fix, then watch the same
  reproduction pass.
- Run the checks that the repo's CI runs (typecheck, lint, tests).
- Add one focused test that fails without the fix, when the behavior has none
  and the repo has a test setup.
- For changes to shared helpers, public interfaces, schemas, or wire formats, use [blast-radius](../blast-radius/SKILL.md) for downstream caller proof.
- For UI and runtime behavior, run the app and look at the change. Green mocked
  tests do not prove that the user experience works. Attach screenshots to the
  PR when they help and you have a way to upload them.

When you cannot find a way to prove a change, you do not have full confidence.
Ask the user.

## Merge gate

Read back the target and candidate immediately before integration or handoff. All applicable conditions must hold:

- Proof covers the final diff. Required checks passed for the current revision or applicable integration candidate. Pending, failed, and unknown results cannot clear the gate.
- Independent review covers the current candidate. Actionable findings meet [Review Loop's closure rules](../review-loop/SKILL.md#3-answer-findings). Required reviews and approvals are complete, and no human review still requests changes.
- The candidate is up to date with the configured integration target. On hosted routes, verify mergeability as well as the target tip, even when the service has no freshness rule or queue. If the target advances, refresh the candidate under project history rules and rerun affected proof, review, and checks before retrying.
- The route can apply the allowed integration method to the verified candidate under the project's branch rules. Use a revision guard when available. If the operation cannot safely be tied to that candidate, report the blocker. Keep a required queue and wait until the host confirms the request merged. Never bypass branch protection or treat an accepted queue entry as a completed merge.

## Asking the user

Use the host's available question or handoff tool when one exists, so a real blocker stays visible. Do not call an upstream tool name that the current host does not expose. Put all the context in the question:
the destination or request link, what blocks you, and the options with your recommendation first.

Ask only when you cannot continue alone:

- You cannot prove the change.
- The merge gate cannot pass, and you cannot fix that yourself.
- The next step is outside the grant above: deleting data, touching production,
  changing things outside the repo, closing a PR, or force-pushing any other
  branch.
- The goal is ambiguous in a way that changes the result.
- Another change makes this one obsolete.

Decide everything else yourself with sensible defaults, and list those decisions
in the report.

If no question tool is available, or the tool returns no answer, take the safe
path: leave the candidate unintegrated and state the blocking question up front.
