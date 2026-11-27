---
name: repo-discovery
description: Find a target project's workspace, runtime, package manager, and build, test, and lint commands when project guidance is missing or incomplete.
---

# Repo discovery

Read the [host contract](../ai-engineering/references/host.md) before using this component.

Find the development path for the requested change. Keep any usable project guidance and fill only its gaps.

1. Locate the affected package or service. Read its nearest project instructions, README or CONTRIBUTING section, then the root's workspace or task-runner configuration where needed. Exclude the instruction pack and unrelated packages from the target search.
2. Read the relevant manifests, lockfiles, build scripts, and CI job definitions. Use the CI job's working directory, runtime setup, command flags, and task dependencies to understand how the commands fit together. Inspect referenced script definitions before running them.
3. Resolve the package manager from explicit project settings and matching lockfiles. In a monorepo, distinguish root orchestration from the affected package's commands. Do not invent a conventional command when no script or configuration supports it. Name conflicting or missing guidance instead of silently picking a tool or runtime.
4. Record a short command plan in the target's existing task notes or handoff. For build, test, and lint, give the working directory, exact command, source file and section, required setup, and whether the command is discovered, run, unavailable, or blocked. A command found in CI has not thereby passed locally.
5. Run the relevant commands within the actual task's scope and permissions. Discovery itself is read-only. Setup, installs, migrations, deployments, and external writes need their existing authorization. When a command cannot run, retain that gap in the proof rather than guessing a replacement or claiming a pass.

The output is the command plan and observed results. Continue with the selected engineering method using those commands. Discovery does not create project instructions, change configuration, or add a new approval checkpoint.
