# History and recovery

## Find what changed

Start from the observed behavior and the revision where it occurred. Verify the relevant refs
exist locally. Check for shallow history, renames and a different deployment branch before
concluding a change is absent.

| Question | First useful comparison |
| --- | --- |
| What did the topic introduce? | `git diff base...topic` from the merge base to the topic tip |
| What differs between these snapshots? | `git diff A B` including changes on either side |
| When did a string appear or disappear? | `git log -S'needle' -p -- path` finds changes in occurrence count |
| Which patch changed a matching line? | `git log -G'pattern' -p -- path` searches added and removed lines |
| Where did this code come from? | Follow one renamed path with `git log --follow -- path`. Use line blame as a lead and inspect the parent. |

When a search stops at a rename, trace the names first, then search the earlier path at the
relevant revision. Combining a content filter with rename following can hide the introduction.

Prove a suspected regression with the same focused check on both sides of the change where possible.
For a long range, bisect in an isolated checkout with known good and bad endpoints. In an automated
bisect return 0 for good, 1 for the reproduced defect and 125 for untestable revisions. Keep build
failures unrelated to the defect out of the verdict. Read the reported first bad commit before
ending the bisect you started. The last checkout can be a **good** midpoint. Report the evidence,
commit and path, or the remaining candidate range if the evidence cannot isolate one commit.

## Keep concurrent work intact

Check existing worktrees and branch ownership. Prefer the host's workspace mechanism when it manages
checkouts. Never move a branch out from under another session. Worktrees share refs and the stash.
Clean up only disposable resources you created after verifying no work would be lost.

## Reconcile branches

- Fast-forward when the current branch is an ancestor and the task calls for updating it.
  For divergence, inspect both sides and follow repository policy. Prefer preserving shared history.
- Before a requested rewrite, record original tips and a recoverable local reference. Identify
  dependent branches and the precise range to replay. Never rewrite a published branch without
  explicit authorization covering that history.
- During conflicts compare the common ancestor, both changes and their callers. In a rebase,
  the side called “ours” represents the history being replayed onto. Resolve by intended behavior.
  Regenerate derived files from resolved inputs using project tooling. Check unresolved entries,
  inspect the staged resolution, then continue only the operation you own or were asked to finish.
- Compare the old and new patch series with `git range-diff` when applicable. Check the final
  behavior too. If authorized to replace remote history, use an explicit lease tied to the
  previously inspected remote SHA, `--force-with-lease=refs/heads/<branch>:<expected-sha>`.
  If it fails, inspect the intervening work. Never refresh the lease blindly.

## Recover work

Stop writes that could overwrite evidence. Check status, operation state, local reflogs, stashes
and other worktrees. Inspect candidate commits before restoring them. Preserve a found commit on
a separate recovery branch when authorized. Reflogs cannot guarantee recovery of uncommitted edits.
Prefer a revert for a published mistake. Identify the intended mainline before reverting a merge.
Do not abort someone else's operation, discard files, delete refs or bypass protections without
authorization for the specific consequences.
