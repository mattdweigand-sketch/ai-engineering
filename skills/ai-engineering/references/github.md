# GitHub integration

Follow the [host contract](host.md) and the common [File PR](../../file-pr/SKILL.md) and [Babysit PR](../../babysit-pr/SKILL.md) methods. Verify the selected GitHub hostname, repository, source, and target before any write. Use repository-qualified requests when using `gh`. Fetch the target branch from the bound remote when checking the base; the remote name may differ from `origin`.

## Submit

Use the GitHub tools available for the bound repository. If `gh pr create` fails due to GraphQL quota, first check whether the intended PR already exists. Use the REST create endpoint if needed and preserve the selected source (including its owner for a fork), base branch, and draft policy:

```bash
gh api repos/<owner>/<repo>/pulls -f title=... -f head=... -f base=... -F body=@<file>
```

Include the required draft state and host selection when applicable. Read back the created or existing PR and verify its identity and head.

## Watch

Choose the available native watcher or the bundled helper. Use one watch per PR under the host contract. A wake only triggers current-state readback. All watchers on an account share the GitHub rate limit.

### In T3 Code: `watch_pull_request`

Handle the existing checks and comments first. Then call
`watch_pull_request` and end your turn. T3 Code wakes you with a message when
a check fails, the required checks pass, someone comments or reviews, or the
branch conflicts.

- **Only the thread that owns the PR watches it.** If you are a delegated
  child task (a reviewer, a Sol round, any `delegate_task` child), never call
  `watch_pull_request`. The parent owns the PR. Do not watch PRs you are not
  working on.
- **A wake is news, not a merge decision.** Check the merge gate yourself.
- **Unwatch when you hand off.** A watched thread stays in Working and out of
  the user's inbox. When you stop (ready, blocked, or asking the user a question),
  call `unwatch_pull_request` first. A merge or close ends the watch on its
  own.
- **"Stopped watching, could not read it"** usually means GitHub's rate limit
  is used up. Run `gh api rate_limit --jq .resources.graphql` before you
  watch again. If `remaining` is near 0, wait for `reset` with one background
  command, then watch again. Never watch again in a tight loop.

### Everywhere else: `pr-wait`

Wait with [scripts/pr-wait](../../babysit-pr/scripts/pr-wait) from Babysit PR (use its absolute path). The helper requires Python 3.9 or newer and an authenticated `gh`. Use it for github.com with that hostname pinned for the process. The helper keys state by repository and PR number. Use a native or documented watch tool for other GitHub hostnames.

```bash
GH_HOST=github.com /path/to/pr-wait <pr> --repo owner/name --until <ready|green|any-change>
```

It prints one line per real event. It exits 0 when the `--until` condition is
met or the PR merges, 1 when it needs you (a required check failed, conflicts,
unresolved threads, PR closed), and 2 on bad input.

- `ready` (default): required checks green, Greptile or Macroscope reviewed the
  head, and no unresolved threads. Use when those bot reviews are relevant.
- `green`: wait for CI checks.
- `any-change`: exit on the first observed event. After CI is green, use this
  mode for events the helper can observe, including new human reviews and
  the merged state. Use a documented lifecycle watcher or status operation
  for required events the helper does not observe.

The helper's readiness conditions supply observations. Read target-required
checks, reviews, discussions, and permissions separately. While queued, wait
for confirmed merge using an operation that can observe that transition.

In Claude Code, run it with the Monitor tool (`timeout_ms: 3600000`), so each
line wakes you. Without a monitor, run it as one long command. It ends on its
own.

Start it again after you push, after you handle an exit 1, and after a resume.
It remembers what it already reported. If another process owns the watch,
reuse it or stop the owned watch and confirm exit before restarting.

When an event needs no action, wait quietly. Yield a turn only if a native
watch guarantees it will resume this task.

## GitHub rate limits

`gh pr create`, `gh pr view`, and `gh pr checks` use GraphQL. When GraphQL is
used up, the REST limit is separate and usually still has room. Use
`gh api repos/<owner>/<repo>/pulls/<n>` to read a PR, and
`gh api repos/<owner>/<repo>/commits/<sha>/check-runs` for checks.

## Verify and merge

Read the required checks and reviews for the current head, unresolved required discussions, mergeability, and queue or auto-merge state. Greptile or Macroscope output supplies evidence only where the target requires it. If the repo has `.macroscope/check-run-agents/*.md`, read its rules before replying to a Macroscope finding.

The bundled helper reports when new base commits touch PR files and when the PR becomes BEHIND or DIRTY. The native T3 Code watcher reports conflicts only. In either case, refresh the configured target tip directly and verify freshness before merge even if the PR is green and mergeable.

Use the repository's permitted GitHub merge method and enforce the expected head when supported, for example with `gh pr merge --match-head-commit <reviewed-sha>`. Apply the [Full Send merge gate](../../full-send/SKILL.md#merge-gate), preserve required queue or auto-merge handling, and never use `--admin`. Verify the merged result is for the same PR, target, and reviewed source head or its verified integration candidate. If the source changes in the queue, revalidate before further writes. If it already merged and the reviewed revision cannot be confirmed, report that discrepancy. Squash or rebase can produce a different result SHA from the source head. For Full Stop, honor its automatic-integration controls and read them back before handoff.

## Helper state

The bundled helper uses the github.com binding in the watch instructions above. It keeps restart state and a process lock under `~/.local/state/pr-wait/`. After the helper stops, the operator can remove that state directory to clear its local watch history.
