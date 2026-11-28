# AI Engineering

AI Engineering gives coding agents a workflow for testing a change, getting independent review, and fixing verified findings. On GitHub, the agent can also open the pull request, watch CI and review feedback, and carry the change through an authorized merge. It handles routine rounds on its own and pauses for any required human approval.

## Full Send

[Full Send](skills/full-send/SKILL.md) is the end-to-end workflow. Ask for it when you want the agent to finish and test a change, take it through review, and stay with the pull request until GitHub confirms it has merged. The agent handles the routine rounds on its own and pauses when it needs a decision or required approval.

Full Send uses three components you can also run on their own.

1. [Review Loop](skills/review-loop/SKILL.md) gets an independent review, fixes verified findings, and has the reviewer check the revised change.
2. [File PR](skills/file-pr/SKILL.md) opens or updates the pull request with a summary and test evidence.
3. [Babysit PR](skills/babysit-pr/SKILL.md) watches CI and review feedback. When a real issue turns up, the agent fixes it, verifies the fix, pushes, and resumes watching.

Full Send merges once the latest commit meets the repository's requirements. [Full Stop](skills/full-stop/SKILL.md) runs the workflow through a merge-ready handoff so you can merge it yourself.

Potato Stack contributes methods for local and hosted Git repositories. [TDD](skills/tdd/SKILL.md) reproduces bugs before fixing them, [Interrogate](skills/interrogate/SKILL.md) verifies review findings, and [Blast Radius](skills/blast-radius/SKILL.md) checks that shared changes still work for downstream callers. Find design and other methods in the [component router](skills/ai-engineering/SKILL.md).

## Repository support

The current Full Send and Full Stop release paths use GitHub. The [proposed refactor](FULL-SEND-SPEC.md) defines one workflow for local Git and hosted repositories. The local route would use the project's checks and an authorized local merge. Hosted routes would use the platform's tools for submission, CI, approvals, and merge confirmation.

## Get started

Point your coding agent at [AGENTS.md](AGENTS.md), name the target project, and tell it where to stop. For example, “Use Full Send to take this change through review, CI, and merge.” The agent can read the Markdown from GitHub, a local checkout, or a copy in your project. No plugin or skill registration is required.

## Repo map

```text
ai-engineering/
├── AGENTS.md          Start here
├── CONTEXT.md         Reading paths and file owners
├── FILE-MAP.md        Full file list
├── FULL-SEND-SPEC.md  Proposed local and hosted routes
├── VERSION            Pack release version
├── UPDATING.md        How to update the pack
├── skills/            Workflow components, router, and source licenses
├── scripts/           Pack checks and file-map generation
├── evals/             Tests, results, and known gaps
├── sources.json      Upstream versions and original file hashes
├── SELECTION.md      What was kept and changed
└── AUDIT.md          Tuning decisions and verification
```

## Credits

- [pstack](https://github.com/cursor/plugins/tree/b7b93c36be9bcc36a74db438e0fd385d660bc559/pstack) by Lauren Tan. [MIT license](skills/ai-engineering/licenses/pstack.txt).
- [tstack](https://github.com/t3dotgg/tstack) by Theo Browne. [MIT license](skills/ai-engineering/licenses/tstack.txt).

The [source notices](skills/ai-engineering/NOTICE.md) retain both credits. [sources.json](sources.json) records pinned upstream commits and original file hashes.
