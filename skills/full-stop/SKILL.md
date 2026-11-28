---
name: full-stop
description: Prepare a scoped Git change for the user to integrate. Use for full stop or a request for a ready but unmerged branch or pull request.
---

# Full Stop

Read the [host contract](../ai-engineering/references/host.md) and use [Full Send](../full-send/SKILL.md) through its merge gate. Full Stop hands off the scoped candidate for the user to integrate. A rhetorical “full stop” grants no write.

## Keep the target unchanged

Perform scoped commits, pushes, and branch updates within the user's grant and project policy. Never merge, enable auto-merge, enter a merge queue, push to the target branch, bypass a gate, or delegate integration.

On a hosted route, read the existing request before starting work. Disable authorized automatic merge and remove the request from any merge queue before work begins. Verify both controls again before each push or request update and at handoff. For a new request, verify the creation path will leave it unmerged, then read back the controls. If automatic integration cannot be ruled out or disabled within scope, stop before writing. Report any control changes. If another actor already merged the request, report the observed result.

## Handoff

Reread the target, candidate, proof, and review. On a hosted route, verify the live request is open, ready for review, mergeable, and configured to remain unmerged. Release its watcher before handing off. On the local route, verify readiness without moving the target ref.

- **Ready to merge:** All readiness conditions pass.
- **Waiting for required approval:** Only mandatory approval remains, confirmed by current evidence.
- **Blocked:** Report the remaining gate, what you tried, and what is needed.

Report the candidate and target refs and revisions, request link if applicable, check and review outcomes, and remaining risks. Confirm the request is still unmerged or the local target is unchanged by Full Stop.
