---
name: full-send
description: Carry a scoped engineering change through proof, review, and a merged pull request when the user clearly requests full send.
---

# Full Send

Read the [host contract](../ai-engineering/references/host.md) before using this component.

When the user clearly requests full send for this engineering change, own the requested path from its current state to a merged PR. Do not infer that request from unrelated uses of the phrase.

## Scope and testing

The user's actual request and the target repo's rules define the grant. A clear request to take this change through a merged PR includes those scoped steps when the target permits them. This skill does not override a required approval, expand testing access, authorize production changes, or grant a history rewrite on another branch. Resolve only genuinely missing authority and reuse grants already given for this task.

Use the proof methods the change needs within that scope. Follow the repo's commands, isolation, and permission rules. If proof requires an action outside the grant, report the missing action and wait rather than weakening the proof claim.

## Steps

1. **Finish the change.** Complete the goal from the user's request with the
   smallest change that works. Fix the case that happened, not every case
   that could. If you are on the default branch, create a branch first. Update against the current base before proof and review when the target process requires it.
2. **Prove it.** Get proof for every change you made. See "Proof".
3. **Get feedback.** Use [review-loop](../review-loop/SKILL.md) to verify changes.
4. **File the PR** with [file-pr](../file-pr/SKILL.md). Add one short line on proof. If a base update changes the reviewed candidate, rerun affected proof and independent verification before shipping.
5. **Babysit the PR** with [babysit-pr](../babysit-pr/SKILL.md). Fix real findings and CI
   failures. Get proof for each fix before you push it.
6. **Merge** when the merge gate passes.
7. **Report** in your final message: the PR link, the merge commit, your proof,
   and each decision you made for the user.

Stay active from step 1 to step 7. If you end your turn while checks or bots are
pending, the work stops, because nobody will prompt you again. Wait with the
watcher from `babysit-pr`, so something wakes you when the PR changes. Use the native watcher when available. If you stop before merge, release a native watch when the host requires it.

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

Full confidence means all of these are true on the latest commit:

- Your proof covers every change in the diff.
- Required checks are green.
- Required reviews have finished, and actionable findings meet [review-loop's closure rules](../review-loop/SKILL.md#3-answer-findings) for the current candidate.
- No human review still requests changes.
- The branch is up to date with the default branch, and GitHub reports it as
  mergeable.

Merge with the method the repo uses. Check the allowed methods and recent merged
PRs. If the repo uses a merge queue or auto-merge, stay until GitHub reports the
PR as merged. Merge through branch protection as configured. Never use `--admin`
or other bypasses. A bot request is evidence to assess. Never dismiss a target-required human review because of model confidence.

## Asking the user

Use the host's available question or handoff tool when one exists, so a real blocker stays visible. Do not call an upstream tool name that the current host does not expose. Put all the context in the question:
the PR link, what blocks you, and the options with your recommendation first.

Ask only when you cannot continue alone:

- You cannot prove the change.
- The merge gate cannot pass, and you cannot fix that yourself.
- The next step is outside the grant above: deleting data, touching production,
  changing things outside the repo, closing a PR, or force-pushing any other
  branch.
- The goal is ambiguous in a way that changes the result.
- Another PR makes this one obsolete.

Decide everything else yourself with sensible defaults, and list those decisions
in the report.

If no question tool is available, or the tool returns no answer, take the safe
path: leave the PR open and unmerged, and start your final message with the
question.
