---
name: babysit-pr
description: Monitor a hosted pull request or merge request through review and CI.
---

# Babysit PR

Read the [host contract](../ai-engineering/references/host.md) before using this component.

Bind a hosted request and the permitted operations before starting. Use the [GitHub route](../ai-engineering/references/github.md) for GitHub. For another service, use the target project's documented status and watch tools. Use one watcher under the host contract. If the service has no available watcher, use its documented way to wait for or query the required state. Continue while it can advance the task. Report a pending or inaccessible gate if the tools cannot provide the needed evidence. Do not invent a watcher or a tight polling loop.

Read the current request and handle existing check or review events before waiting. On wake, reread the actual head, target, checks, and reviews. Resume the watch after pushing a verified fix. Stop the owned watch when you hand off or complete the task.

## Reviews

Use check results for the current head. Recheck unresolved earlier findings against the current candidate, and drop them only when evidence shows they are fixed or stale. An unrelated push does not resolve a finding. Verify every bot
finding against the source before changing code. Fix real findings and CI
failures, distinguish repository failures from infrastructure flakes, and record a written reason when dismissing false positives. External replies require the existing scoped grant.

Use the target repo's policy to decide which bots and reviews gate release. Do not downgrade a required review based on its vendor name.

If a review bot leaves feedback you believe is not worth addressing, draft a written reason in the task record. Post or resolve the comment only when the user's request authorizes that external action. Use the [leaving-pr-comments](../leaving-pr-comments/SKILL.md) skill
for every comment posted on the user's behalf.

Screenshots and videos help as well, when you have a way to upload them.

Keep the PR at the size the user's goal needs. Review loops tend to grow a
PR one cheap-looking fix at a time. Fix real bugs in the intended case.
Decline the rest with a written reason, and list them as follow-ups:
unneeded tests, guards for edge cases that do not matter, extra integration
or compatibility, and small performance costs. Prefer the fix that deletes or
narrows code.

## Base branch and merging

Refresh the configured target using the selected route. Before declaring readiness, verify the candidate is up to date, including on projects without an enforced freshness rule. Follow the target's history policy for updates and rerun affected proof and current review before pushing a changed candidate.

If an overlapping request makes this one obsolete, stop monitoring and report it. Closing it requires authorization. Stay quiet when an event needs no action. Read required reviews, check coverage, unresolved threads, mergeability, and the current candidate before claiming readiness. A watcher result cannot clear a gate. Merge only when requested and authorized, using the [Full Send gate](../full-send/SKILL.md#merge-gate) and the selected service's documented merge and result readback. Otherwise hand off the observed state.
