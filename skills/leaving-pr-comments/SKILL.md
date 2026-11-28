---
name: leaving-pr-comments
description: Format a hosted change-request comment or review reply that the user has authorized. This skill supplies formatting, not permission to post.
---

# Leaving PR Comments

Read the [host contract](../ai-engineering/references/host.md) before using this component.

Use the user's and target repo's comment format. If agent attribution is required, use only the verified model or host name and the verified user identity. Do not invent a name, force an emoji, or add a signature to text the user asked to post verbatim.

Before posting, check the entire comment, including quoted text and attachments, for secrets and private details. This formatting skill does not authorize posting, resolving a thread, or dismissing a review.

Write the comment itself in a direct style:

- Lead with the conclusion.
- Cite the relevant code, behavior, check, or reproduction.
- Keep it concise and avoid filler, canned thanks, or status narration.
- Distinguish verified facts from judgment.

Preview the final Markdown before posting so quoting and blank lines render as
shown. After posting, verify the comment or review URL or ID from the selected service.
Resolve a review thread only after its response was posted successfully.
