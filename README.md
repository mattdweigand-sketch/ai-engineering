# AI Engineering

Selected pstack and tstack components in one repo.

The original task skills stay separate. Their useful detail is preserved. Changes resolve overlap, host dependencies, and conflicting rules.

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

Start with [ai-engineering](skills/ai-engineering/SKILL.md), or use a selected component directly. Examples include `$architect`, `$tdd`, `$review-loop`, `$interrogate`, and `$full-stop`.

The portable unit is the whole `skills/` collection. Peer links and the shared host contract require it to stay together. No skills are installed by creating this repo.

## Selection and changes

[SELECTION.md](SELECTION.md) records the component choices and overlap decisions. [AUDIT.md](AUDIT.md) records the skill-tune findings, applied changes, and independent verification. [sources.json](sources.json) pins source commits and file hashes.

The source methods were selected by inspection. [Evaluation results](evals/RESULTS.md) state what has actually been tested. They do not establish a general ranking of either source pack.

## Checks

```sh
python3 scripts/validate_pack.py
```

This checks package structure, links, declared components, and source metadata. Agent runs and the bundled watcher are checked separately. The check does not authorize a release or enforce a GitHub gate.

The selected components retain the [pstack and tstack MIT notices](skills/ai-engineering/NOTICE.md).
