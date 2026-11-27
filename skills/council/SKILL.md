---
name: council
description: Get several independent model perspectives on an engineering change or design when the user explicitly asks for a council review.
---

# Council

Read the [host contract](../ai-engineering/references/host.md) before using this component.

When fixes are authorized, address known issues and run relevant checks before the audit. For a review-only request, inspect the current candidate without changing it. If the user wants to discard the implementation
and explore new ideas, skip fixes to code being replaced.

Bring in three delegates to help with the user's request, usually for review
or feedback. Use one strong model from each of three different providers, at
high reasoning effort. If the user's instructions name council members, use
those. Otherwise pick the latest flagship model from each provider, using only identities the host actually exposes.

Use the current host's available model-discovery and delegation tools to resolve and start the reviewers. Do not call platform-specific tool names that are not exposed. If you cannot reach three providers, or a named
member is unavailable, report it instead of substituting.

Give each delegate the request and relevant context. For review or feedback,
keep their work read-only. Collect their responses and summarize the useful
findings, disagreements, and recommended next steps.

Do not wait idle. When a result arrives, check its findings against the code
at once and decide what to fix while the other delegates run. Do not edit
files while a delegate still reviews the same checkout. If the user's
instructions mark a delegate as non-blocking, do not wait for it; treat a
late result as feedback and do not record its score.

For a code review, ask each delegate for a score out of 10.
Count each full review pass as one round.
A fresh review after fixes starts a new round.

If the work ends in a pull request, put the results in the PR description.
Put this section before the model and harness line at the end:

```markdown
## Council review

Rounds: 2

| Delegate | Round 1 | Round 2 |
| --- | --- | --- |
| Claude Opus | 7/10 | 9/10 |
| GPT Sol | 8/10 | 10/10 |
| Gemini Pro | 7/10 | 9/10 |
```

If a delegate gives no score, write `no score`. Do not invent one.
If the PR is open, edit the description. Do not post a comment for this.
If there is no PR, put the same results in the final reply only.

For a read-only council request, report findings and stop. If fixes are separately in scope, use the round budget and stable ledger from [review-loop](../review-loop/SKILL.md). Each full panel pass counts as one round. Recheck a changed candidate and stop on the budget or a genuine unresolved dispute. Satisfaction alone is not a reason for another round.

Do not let repeated reviews result in scope creep. It is your job to fight to
keep scope limited.
