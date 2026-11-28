---
name: file-pr
description: Open or update a concise hosted pull request or merge request.
---

# File PR

Read the [host contract](../ai-engineering/references/host.md) before using this component.

Bind the hosted destination and source under the host contract, including fork identity when applicable. Read the current target and review the scoped diff against the resolved base. Find an existing request with matching source and target before creating another. An existing request to another target is a different destination.

PR titles usually become commit messages, so follow the repository's title
conventions. Look at recently merged PRs and Git history for examples. Prefer a
concise, human-readable title that explains why the change matters:

BAD

> perf(server): negotiate permessage-deflate on the websocket

GOOD

> perf(server): cut websocket frame size by 70%+ with gzipping

Open the description with a simple explanation of the problem based on the
user's original prompt, then briefly explain the solution. Do not lead with an
implementation inventory:

BAD

> Removed implicit workspace carry-over from every "new thread" entry point (cmd+n / cmd+shift+o, sidebar v1/v2 buttons, command palette). New threads inherit only the project from context; branch, worktree, and env mode always come from the configured defaults. Deleted buildContextualThreadOptions, startNewThreadInProjectFromContext, and the v1 sidebar's seed-context machinery.

GOOD

> My "new worktree" default was ignored when starting new threads on existing worktrees. Super unintuitive. Now your preferences always apply.

End the description with the public model name and harness that made the
changes, for example `Created with <model> in <harness>.` Include subagent
models that wrote part of the change. Use the model name the harness reports.
If model identity is unavailable, name the harness without guessing a model.

Before submission, check the title, description, quotes, and attachments for
secrets and private details.

Use the target repo's required draft or ready state, accounting for when review bots run. If there is no policy, open a ready request only when the work is ready for review. Use the [GitHub route](../ai-engineering/references/github.md) on GitHub or the selected project's documented request tools on another host. For Full Stop, check its automatic-integration controls before writing.

Read back the request ID, URL, source, target, head, and draft status. After an uncertain write, verify existing state before retrying. If the user asks you to watch the request, follow [Babysit PR](../babysit-pr/SKILL.md).

Do not post a follow-up PR comment unless it serves the user's request. When a
comment is needed, use the [leaving-pr-comments](../leaving-pr-comments/SKILL.md) skill.
