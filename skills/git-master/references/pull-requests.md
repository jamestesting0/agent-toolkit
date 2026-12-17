# Pull requests

Use the host's repository and review tools where available. Follow its rules for linking,
monitoring and notifications. Keep the workflow usable with the repository's supported tools.

## Establish the target

Resolve the repository, PR number, base, source repository and head SHA. Check for an existing
PR from that source branch before creating one. Respect draft status and branch protections.
Review alone ends at findings. Monitoring alone authorizes observation and reporting.
For “get it ready to merge”, handle authorized fixes and checks, then leave the PR open.
Check for auto-merge or a queue entry up front. If either conflicts with a hold, pause
any action that could cause a merge until the conflict is resolved within your authority.

When taking over stale or unfinished work, recover the original goal and compare it with
the current base before replaying commits. If the goal is already met, show the evidence
and ask before closing unless authorized. Otherwise retain useful work and contributor
credit. Check branch ownership before updating someone else’s PR.

For a stack, map each PR to its actual parent. Review each layer against that parent and the
combined result against the final target. For example, if a UI branch depends on an API branch,
compare UI to API first. A squash merge of API can leave its old commits in UI's history.
Verify the new base and remaining patch before retargeting or replaying the child. Preserve
unreviewed changes. Authorization to merge one layer does not automatically cover its siblings.

## Publish and follow through

- Verify the branch was published. Reuse the active template. Describe the user-visible outcome,
  consequential decisions, checks run and remaining limits. Keep private logs and secrets out.
- For a change request, test the reviewer's premise against current code. Fix confirmed issues
  when repairs are authorized. Do not broaden the task to satisfy speculative suggestions.
- Match CI and approvals to the current head and required integration result. Distinguish
  obsolete runs, missing checks, pending jobs and failures. Inspect the first actionable error.
  Retry transient failures when authorized. Never silence a failing check to get a green result.
- If completion depends on pending checks or reviews, use the host's watch mechanism when
  available. On notification, inspect what changed and carry forward unresolved findings
  even if they predate the latest push. Recheck any approval or evidence the push invalidated.

## Check readiness

Before reporting ready or merging, confirm the intended base and current head, mergeability,
draft status, required checks and approvals, blocking threads and change requests. Distinguish
a PR awaiting human approval from one ready to merge. Report any blocker with the PR link.

## Merge only when requested

Use an expected-head match when supported. If the head moved, inspect the delta and
reassess it. Respect the allowed merge method and the user's preference.

A queued merge is pending. Confirm the merged state and resulting revision on the target.
For squash or rebase, the original head need not be an ancestor. Verify the resulting patch
or tree against the expected integration, allowing for concurrent base changes. Preserve local
work and other worktrees when synchronizing. Never infer permission to delete unrelated branches
or deploy the result.
