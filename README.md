# AI Engineering

The premise of AI Engineering is that a coding agent should **prove a change works, get independent review, and follow through on verified findings**. The skills give it repeatable ways to do that, from reproducing a bug before fixing it to checking that downstream callers still work.

The agent reads the Markdown skills relevant to its task and follows the target project's rules. It can handle routine review and fix rounds on its own and pauses for required human approval.

## Full Send

[Full Send](skills/full-send/SKILL.md) finishes and tests the change, takes it through review, and confirms it landed in the requested branch. [Full Stop](skills/full-stop/SKILL.md) uses the same readiness checks and hands you the change to merge.

Full Send uses these components, which you can also run on their own.

1. [Review Loop](skills/review-loop/SKILL.md) gets an independent review, fixes verified findings, and has the reviewer check the revised change.
2. [File PR](skills/file-pr/SKILL.md) opens or updates a hosted pull request or merge request with a summary and test evidence.
3. [Babysit PR](skills/babysit-pr/SKILL.md) watches hosted CI and review feedback. When a real issue turns up, the agent fixes it, verifies the fix, pushes, and resumes watching.

Potato Stack contributes methods for local and hosted Git repositories. [TDD](skills/tdd/SKILL.md) reproduces bugs before fixing them, [Interrogate](skills/interrogate/SKILL.md) verifies review findings, and [Blast Radius](skills/blast-radius/SKILL.md) checks that shared changes still work for downstream callers. Find design and other methods in the [component router](skills/ai-engineering/SKILL.md).

## Repository support

- **Local Git.** Run the project's checks and use an authorized fast-forward to the named local branch. A remote is optional. [Local Git route](skills/ai-engineering/references/local-git.md)
- **GitHub.** Use the GitHub route for PRs, CI, required approvals, and merge confirmation. [GitHub route](skills/ai-engineering/references/github.md)
- **Other Git hosts.** Use the project's documented tools when they can submit the request, verify required checks and approvals, and confirm the merge. Coverage is simulated. [Host contract](skills/ai-engineering/references/host.md#integration-route) · [Evaluation results](evals/RESULTS.md)

## Get started

Point your coding agent at [AGENTS.md](AGENTS.md), name the target project, and tell it where to stop. For example, “Use Full Send to take this change through review, CI, and merge.” The agent can read the Markdown from GitHub, a local checkout, or a copy in your project. No plugin or skill registration is required.

## Repo map

```text
ai-engineering/
├── AGENTS.md       Start here
├── CONTEXT.md      Reading paths and file owners
├── FILE-MAP.md     Full file list
├── VERSION         Pack release version
├── UPDATING.md     How to update the pack
├── skills/         Workflow components, router, and source licenses
├── scripts/        Pack checks and file-map generation
├── evals/          Tests, results, and known gaps
├── sources.json    Upstream versions and original file hashes
├── SELECTION.md    What was kept and changed
└── AUDIT.md        Tuning decisions and verification
```

## Credits

- [pstack](https://github.com/cursor/plugins/tree/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack) by Lauren Tan. [MIT license](skills/ai-engineering/licenses/pstack.txt).
- [tstack](https://github.com/t3dotgg/tstack) by Theo Browne. [MIT license](skills/ai-engineering/licenses/tstack.txt).

The [source notices](skills/ai-engineering/NOTICE.md) retain both credits. [sources.json](sources.json) records pinned upstream commits and original file hashes.
