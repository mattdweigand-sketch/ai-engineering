# AI Engineering

A reusable set of engineering instructions drawn from pstack and tstack. Point an agent at this repo or copy it into a project.

Start at [AGENTS.md](AGENTS.md). No plugin, installer, or skill registration is needed. The `SKILL.md` files are Markdown instructions that the agent reads as needed.

## Point an agent at this repo

Paste this into the agent working on your project. Replace the project path and task.

```text
Read https://github.com/mattdweigand-sketch/ai-engineering/blob/main/AGENTS.md
and use its engineering instructions.
The target project is /path/to/project.
[Describe the task and where to stop.]
```

The agent needs access to the linked files and your project. A local checkout path can replace the URL. The instruction repo supplies the methods. Your project supplies its own code, context, commands, and rules.

## Copy it into a project

Download this repo's source ZIP and unpack it as `.ai-engineering/` inside the project. Keep the `skills/` tree and license notices together. Leave out `.git/`, `.checks/`, and caches when copying a local checkout.

Then paste this into the agent working in that project.

```text
Read .ai-engineering/AGENTS.md and use its engineering instructions.
The target project is the project root, outside .ai-engineering/.
[Describe the task and where to stop.]
```

For later sessions, you can add this pointer to the project's existing agent instructions.

```text
For engineering work, read .ai-engineering/AGENTS.md and follow the selected
instructions within this project's rules.
```

Copying files alone does not tell an agent to read them. Use the prompt or pointer above. The instruction folder remains separate from the files the task changes.

## Components

| Job | Components | Source |
|---|---|---|
| Design and compare approaches | architect, arena | pstack |
| Understand code and decisions | how, why | pstack |
| Test fixes and downstream effects | tdd, blast-radius, benchmark-checklist | pstack |
| Challenge a change with reproductions | interrogate | pstack |
| Review and fix in bounded rounds | review-loop | tstack sol-loop, with pstack proof methods |
| Get several review perspectives | council | tstack |
| Open and follow pull requests | file-pr, babysit-pr | tstack |
| Continue or update existing work | takeover, modernize | tstack |
| Complete a change through merge | full-send | tstack |
| Prepare a change and leave it unmerged | full-stop | tstack |
| Format an authorized PR reply | leaving-pr-comments | tstack |

Five short pstack principles support these skills. They are loaded where a component needs them.

The [entry instructions](AGENTS.md) lead to the [component router](skills/ai-engineering/SKILL.md). You can also ask the agent to read a specific component directly, such as [architect](skills/architect/SKILL.md), [tdd](skills/tdd/SKILL.md), or [review-loop](skills/review-loop/SKILL.md).

The original task methods stay separate. Read only those needed for the task. Peer links and the shared host contract require the `skills/` collection to stay together.

## Selection and changes

[SELECTION.md](SELECTION.md) records the component choices and overlap decisions. [AUDIT.md](AUDIT.md) records the skill-tune findings, applied changes, and independent verification. [sources.json](sources.json) pins source commits and file hashes.

The source methods were selected by inspection. [Evaluation results](evals/RESULTS.md) state what has actually been tested. They do not establish a general ranking of either source pack.

## Checks

```sh
python3 scripts/validate_pack.py
```

This checks package structure, links, declared components, and source metadata. Agent runs and the bundled watcher are checked separately. The check does not authorize a release or enforce a GitHub gate.

The selected components retain the [pstack and tstack MIT notices](skills/ai-engineering/NOTICE.md).
