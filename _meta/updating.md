# Pack versions and updates

[VERSION](../VERSION) identifies the pack release. Its Git tag is `v` followed by that version. [sources.json](sources.json) separately records the upstream pstack and tstack versions.

The [host contract](../skills/ai-engineering/references/host.md#pack-identity) owns the readback for each engineering task. The helper reads only the pack containing the script, needs Python 3, and makes no network calls. Without Python, read VERSION directly and report only the identity visible to the current host.

## Update a checkout

1. Read its version and Git status. Preserve local edits before updating. Do not reset or discard them.
2. Fetch the chosen release tag from this repository and inspect its changes. Use the target's existing update and history rules. Never move an existing release tag to different contents.
3. Read the version again and run `python3 scripts/validate_pack.py`. A clean checkout whose HEAD matches the local release tag reports `release_match` true. That is a local Git comparison, not authentication of the tag's publisher.

## Update a copied folder

1. Read the existing copy's VERSION and note any known local edits. A version label does not establish that its files are unchanged.
2. Download the chosen release tag into a separate staging folder. Keep the current copy intact while comparing it with the staged release, including added and removed files. Reconcile local changes before replacing the copy.
3. Replace the whole pack within the authorized instruction-folder scope, preserving its version, peer links, helpers, and licenses. Keep a recoverable copy of the old folder until the new copy checks out. Keep backups and private task records outside the distributed source tree.
4. Run the new copy's version readback and package validator when Python is available. A folder without its own Git root reports revision, dirty state, and release match as unknown. Record the source release and any retained local changes in the target's existing task notes.

Updates are explicit maintenance tasks. Reading a newer version number during application work does not authorize replacing a project's instruction copy.

## Publish a release

For each pack release, bump VERSION, complete the pack checks and independent review, commit the scoped changes, and create `v<version>` at that exact commit. Push the commit and tag together. Use the existing publication grant. Documentation-only changes may share the same release process. Unreleased checkouts still report their actual revision and dirty state.
