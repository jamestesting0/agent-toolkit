# Pull requests

Use the host's repository and review tools where available. Follow its rules for linking,
monitoring and notifications. Keep the workflow usable with the repository's supported tools.

## Establish the target

Resolve the repository, PR number, base, source repository and head SHA. Check for an existing
PR from that source branch before creating one. Respect draft status and branch protections.
A request to review stops at findings unless the user also requested follow-through.

For a stack, map each PR to its actual parent. Review each layer against that parent and the
combined result against the final target. For example, if a UI branch depends on an API branch,
compare UI to API first. A squash merge of API can leave its old commits in UI's history.
Verify the new base and remaining patch before retargeting or replaying the child. Preserve
unreviewed changes. Authorization to merge one layer does not automatically cover its siblings.

## Publish and follow through

- Verify the branch was published. Reuse the active template. Describe the user-visible outcome,
  consequential decisions, checks run and remaining limits. Keep private logs and secrets out.
- For a change request, test the reviewer's premise against current code. Fix confirmed issues
  within scope. Do not broaden the task to satisfy speculative suggestions.
- Match CI and approvals to the current head and required integration result. Distinguish
  obsolete runs, missing checks, pending jobs and failures. Inspect the first actionable error.
  Retry transient failures when authorized. Never silence a failing check to get a green result.
- If completion depends on pending checks or reviews, use the host's watch mechanism when
  available. Resume from the current revision on notification. A push can invalidate prior
  approval or evidence. Recheck affected paths and all required gates.

## Merge only when requested

Immediately before merging, confirm the target, current head, required reviews, checks and
blocking conversations. Use an expected-head match when supported. If the head moved, inspect
the delta and reassess it. Respect the allowed merge method and the user's preference.

A queued merge is pending. Confirm the merged state and resulting revision on the target.
For squash or rebase, the original head need not be an ancestor. Verify the resulting patch
or tree against the expected integration, allowing for concurrent base changes. Preserve local
work and other worktrees when synchronizing. Never infer permission to delete unrelated branches
or deploy the result.
