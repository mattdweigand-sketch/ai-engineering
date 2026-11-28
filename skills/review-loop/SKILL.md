---
name: review-loop
description: Review a scoped change with an independent reviewer and a bounded correction loop. Use for review loop, sol loop, or repeated review and fixes.
---

# Review loop

Read the [host contract](../ai-engineering/references/host.md) before using this component.

Use an independent reviewer to improve a scoped change in a bounded loop. Preserve the narrow intent and challenge findings with evidence instead of growing the diff to appease a reviewer.

## Budget

Use the target repo's review budget when it has one. Otherwise use these limits.

- Default: 3 rounds total. Round 1 is full. Later rounds check the changed
  content in the scoped candidate and open findings.
- Extend to 5 only for security, permissions, auth, data loss, or
  state/concurrency, while a blocker or should stays open with evidence. Or when
  the user asks.
- Stop early if a round returns only nits. Declined nits need no new round.
  A comment, doc, or format-only edit avoids another full audit only after the reviewer verifies on the current candidate that it changes neither behavior nor task rules. Permission, workflow, and release-rule changes need current review regardless of file type. Required verification still counts toward the round budget.
- One reviewer by default. The reviewer must not start more reviewers. A requested or target-required panel follows [council](../council/SKILL.md).
- Keep a ledger: id, severity, outcome, usage if returned. Never guess it.

## 1. Scope

Run `git status --short`. Do not stash, discard, or include unrelated
changes. Limit review to the change paths if they separate cleanly.
Otherwise stop and ask.

Use the resolved target tip, candidate head, and diff base from the [host contract](../ai-engineering/references/host.md#integration-evidence) when called by an integration workflow. Verify those inputs before review. For standalone work:

- Hosted request: read the request through its bound service to verify the source, current head, and target. Refresh the target via the selected remote, then use its merge base with the candidate. Check out a branch only if clean. Verify the candidate matches the request head or is ahead only by the scoped change.
- Local review: use the base the user names or the project's unambiguous configured review target. Use a local ref for a local target. Refresh a remote base only when the selected target requires it. Use the merge base for a target-branch diff. For an uncommitted-only review with no other base, use `HEAD`. For an unborn repo, identify scoped files and hashes without inventing a commit.

Record the target tip separately from the diff base. If either changes during review, refresh the candidate and give the reviewer the updated base and diff. Earlier approval only covers the revision and scope actually reviewed.

The candidate is base to working tree in those paths, with untracked files. It includes code, instructions, configuration, and task rules. A Markdown-only policy edit is part of the candidate.
Use the same diff method across rounds. Freeze the candidate during each round and bind each verdict to its commit and tree or recorded local snapshot. Any changed candidate needs fresh verification before shipping. State intent and out-of-scope in 1-2
sentences. Run covering checks. Do not send code this change breaks. Note
missing or pre-failing checks in the brief.

## 2. Start the reviewer

Use the independent reviewer the user or target repo named, through the host's available delegation or review tools. If the user explicitly asks for Sol, use a verified available Sol route. Otherwise use a separate native reviewer. Record only the identity, model, and effort the host actually exposes. If a required route is unavailable, report review as pending. Do not substitute self-review or silently replace a named model.

Use an isolated checkout for executed checks. Supply the request, scope, base, candidate commit and tree or local snapshot, and check results. Preserve the reviewer's returned ID so later rounds can address that reviewer. Recheck that the candidate has not changed before accepting its verdict.

Do not edit scoped files while review runs. Wait for the notice. Do not
poll or start a second reviewer. Timeout, error, or no reply is not
approval. On failure, cancel, verify stop, restart with the ledger.

Round 1 brief, without relying on inherited chat history:

```
Review only. Do not edit, commit, push, comment on PRs, or start subagents.
Repo: <abs path> Base: <sha> Intent: <intent> Out of scope: <scope> Checks: <results>
See: git diff <base> [-- <paths>]; git status --short (read untracked).
Read surrounding code. Find bugs, broken callers, mismatch with intent.
Skip style unless it hides a bug. Hold to the smallest change. Give each actionable finding a concrete failure path and an exact code trace or a reproduction command and observed output. A rare authority, data-loss, stale-evidence, or concurrency failure can still block. Unrelated existing issues are notes.
blocker = intended case wrong. should = real bug callers will hit, in intent. nit = rest.
Reply:
VERDICT: APPROVE or CHANGES
S1 [blocker|should|nit] <file>:<line> <claim>. Fix: <suggestion> (stable ids)
```

## 3. Answer findings

Check each finding and severity against its evidence. Reproduce submitted commands when possible, using the proof standard in [interrogate](../interrogate/SKILL.md). An author may dispute with evidence, but may not drop or downgrade a proven failure to get clearance. Only the reviewer confirms that a finding is resolved or unrelated to the candidate. A static code trace remains valid evidence when execution is impractical.

A defect caused by the candidate or an unmet requirement cannot be declined as out of scope. Fix it within the authorized scope or undo the change that caused it. Otherwise keep it open. The user or target policy may explicitly accept a named open finding for the current candidate, subject to all other required checks and review steps. Record that acceptance separately from a fix or reviewer clearance.

- Agree: smallest fix. Prefer delete or narrow over new lock, cache,
  helper, or option. Fix the case that happened. Add one focused test
  that fails without the fix, if intent needs it.
- Disagree: say why, with evidence (file:line, test, output). Keep it open until the reviewer resolves the dispute or the user or target policy accepts it.
- Unrelated issue or nit: propose a decline in one line and list it as follow-up. The reviewer confirms that the decline does not hide a candidate-caused defect or unmet requirement.

Retain every finding ID in the ledger with its author response, reviewer status, and any explicit acceptance. Re-run checks and `git diff --shortstat <base>`. If
review grew the diff, cut first. Do not agree just to end the loop.

## 4. Next round

Start one only if budget remains and a blocker or should is open, the candidate
changed, or approval does not cover the current candidate. Use the saved native reviewer ID or the target's supported follow-up route. Send the round 1 brief,
the ledger (`fixed:` / `disagree:` / `declined:` + evidence), the current base
diff, and the change since last round. Tell the reviewer to check open IDs and the changed candidate content, including task rules.
Ask the reviewer to mark each old id `resolved` or `still open: <reason>`. An accepted open finding remains open in the ledger.

## 5. Stop and ship

Agreed: APPROVE bound to the current candidate's commit and tree or recorded local snapshot, no blocker or should open,
no concern of your own. An explicit acceptance under section 3 can permit a handoff with named findings still open, but is not APPROVE. Stuck: an item stays disputed after two replies,
or budget ends. Show both sides in 2-3 lines each. The user decides.
Budget end is not approval.

Do not push during the loop. Push after agreement or an allowed acceptance under section 3 only if the user asked
to push, ship, or update the PR. If you push an approved candidate to a PR, add above the model
blurb:

`Reviewed with review-loop: <N> rounds with <verified reviewer identity>. Candidate: <verified commit and tree or local snapshot>. Verdict: approved`.

Use that receipt only when the agreement above covers the version being pushed. If the candidate changes before handoff, return to current-candidate verification.

For a handoff with accepted open findings, report their IDs, the current candidate, and the explicit acceptance instead of the approved receipt.

Add `on <effort>` only if verified.

Report: rounds, model, what the review changed, diff size before/after, fixed and
declined findings with reasons, usage if exposed (else say not), pushed or not.
