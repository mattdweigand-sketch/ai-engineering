---
name: deslop
description: "Read-only first-principles audit of a bloated, over-patched, or vibe-coded repo or subsystem to distill real intent and propose ruthless 2-4x simplification. Use only when explicitly asked to deslop, de-slop, rethink, simplify an architecture, or plan a v2 reset. Skip for ordinary scoped changes."
---

# Deslop

Read the [host contract](../ai-engineering/references/host.md) before using this component.

Read-only audit: do not edit files, open PRs, or start a rewrite until the user approves items from the decision list.

Keep the read-only boundary, approval gate, and evidence labels strict. Beyond those, this whole thing is more about the way of thinking than exact rules—every unnecessary hard rule costs reasoning IQ, so treat the audit steps below as pointers to where we want to go, and use reason.

## 1. Find the real intent

Before proposing anything, read every available raw prompt and full transcript about this project (not summaries) with strong recency bias, plus recent Git history, docs, and the actual code. If prior prompt transcripts aren't available here, say so explicitly and work from the repo and commit history.

Take 10 steps back and think deeply in an unbiased way about what the real intentions are—not just what was literally typed along the way. Assume ~90% of past instructions don't matter for the real goal; find the 10% that does. If a literal past instruction conflicts with the real goal, flag it in the decision list instead of silently overriding it.

## 2. Question every big-picture decision and ruthlessly cut

People work with AI by adding more stuff all the time and never zooming out. Assume the core abstractions, data objects, state ownership, and module splits are overly complex or maladapted, with layers of slop and patches that no one has ever questioned—until you've verified otherwise.

Trace recurring bugs and complexity one level up to their root cause instead of adding another layer on top. Question every big-picture abstraction and propose how to ruthlessly get rid of the bloat:

- Aim to cut lines of code and branch count (`if/else` cases) by 2-4x while it works as well or better.
- Cut dead code, redundant layers, and unneeded dependencies.
- Push toward strict typing (zero type errors, discriminated unions where they collapse branches) and clean linting.

## 3. Flag hidden blast radius and proof needs

List any persisted data, schemas, wire formats, external callers, or edge cases a v2 simplification could silently break. Name the smallest behavior-level checks to lock down *before* rewriting (see [Test Behavior, Not Implementation](../principle-test-behavior-not-implementation/SKILL.md)), plus any 0%/100% "lie detector" invariants or random-sample checks (~100 samples) needed for data or batch outputs.

## Output

Explain bottom-up in plain English, defining technical terms immediately in parentheses on first use, with concrete examples from this repo. Zero AI slop or filler.

For every material claim, state whether it is `proven` (cite `file:line` or observed output), a `guess` (with confidence), or `no data` (`no data` beats a guess; avoid "always"/"never" without evidence).

- **Real intent**: the 10% that actually matters today.
- **Core bloat and root causes**: what is over-engineered or patched over, with evidence.
- **Hidden risks and pre-rewrite checks**: what could break and how we prove behavior survives.
- **Decisions**: one uniquely numbered list (`1.`, `2.`, `3.`, ...) covering every proposed cut, redesign, or open question with your recommendation, so the user can reply in shorthand (`1. yes, 2. drop, 3. wdym`).

Once approved, execute through [architect](../architect/SKILL.md) or [arena](../arena/SKILL.md) for the new shape, [blast-radius](../blast-radius/SKILL.md) for caller and schema proof, [interrogate](../interrogate/SKILL.md) to try to break the rewrite or [review-loop](../review-loop/SKILL.md) for bounded independent review and fixes, and [full-stop](../full-stop/SKILL.md) only when the user explicitly requests a ready-but-unmerged branch or PR handoff.
