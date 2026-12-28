---
name: git-master
description: "Manage commits, pushes, branches, worktrees, history, recovery, conflicts and stacked or individual PRs. Use for 'when did this break?', 'take over this PR', 'watch PR checks', 'get it ready to merge' or 'merge it'. Skip routine diff inspection, review alone and general Git explanations."
---

# Git Master

## Core invariants (non-negotiable)

- **Respect the exact endpoint:** A commit stays local unless push was requested; a push does not imply a PR; a review never authorizes edits or a merge. Honor explicit holds and reuse authorization already given.
- **Preserve mixed ownership:** Never clear the index, stash or clobber unrelated edits or already-staged work. Check for in-progress merges/rebases before staging.
- **Verify after the final edit:** Re-run formatters/linters and affected tests (including cross-language callers) after the *last* edit before committing or pushing a release.
- **Audit the full outgoing range:** Inspect every outgoing commit and net diff before pushing the exact reviewed SHA to the confirmed remote and branch; never force-push automatically.

- For a PR, stack, remote checks or hosted merge, read [Pull requests](references/pull-requests.md).
- For history questions, recovery, conflicts, worktrees or a rewrite, read
  [History and recovery](references/history.md).
- For a routine commit or push, use the steps below. Keep routine checks quiet.

## Establish what belongs to this task

Confirm the checkout, current branch or detached HEAD, intended destination and applicable
repository rules. Use an explicit working directory for each repository. Inspect status,
staged and unstaged changes separately, and relevant untracked files. Check for an operation
in progress before touching the index. A resolved merge may still need its merge commit.
If an operation is underway, preserve its index and resolve its status before ordinary staging.
Never split a merge result into path-limited commits.

Use the request, starting state and actual changes to determine ownership. A path you edited
can contain someone else's work. Preserve unrelated changes, including what was already staged.
If the user asked for exactly what is staged, treat the index as the proposed commit.

Batch independent reads. Serialize writes to the same checkout or ref. If a prerequisite fails,
stop dependent operations, diagnose and retry safely. Recheck state after a handoff or interruption.

## Commit the intended change

1. Group changes by what can be understood and reverted together. Keep related tests, migrations
   and required generated output with the behavior. Follow contribution rules and recent subjects.
   Describe the effect in the repository's usual style. Use its configured identity and signing.
2. Stage named paths or selected hunks. Inspect the exact candidate diff, including deletions,
   modes and new files. Check for secrets, machine-specific data and generated noise.
   A plain commit includes **everything** staged. If unrelated paths are staged, a path-limited
   `git commit --only -- <paths>` uses whole working-tree versions of named tracked paths.
   Use it only when every change in those paths belongs. Never use it for a partial-file selection.
3. For mixed ownership within one file, isolate the intended patch and verify both the result
   and the staging state you will leave behind. If separation is ambiguous, ask about the
   specific overlap. For example, if a teammate has staged a schema change and you fixed a
   handler, check whether the handler relies on that schema before committing it alone.
   Never clear the index or stash another person's work to simplify the task.
4. Check the candidate for whitespace errors and leftover conflict markers. Re-run formatters and
   affected checks after the final edit (reuse valid runs only when nothing changed since).
   If unrelated edits could have influenced the tests, verify the isolated result.
   For a conditional gate, resolve authorized blockers and recheck before committing. Leave an
   inconclusive gate open.
5. Respect hooks; never bypass them with `--no-verify` without explicit authorization. If a hook
   edits files, inspect the change and repeat affected checks. Verify the resulting commit against
   the reviewed candidate and check what remains staged or dirty. If the intended change is already
   committed, skip the duplicate and continue any requested push.

## Publish and verify

Confirm the actual push remote and branch, especially with forks. Refresh the destination when
needed. Inspect the **whole outgoing range** and its net diff. For a new branch compare with the
intended base. An earlier local commit can ride along even when the latest commit is perfectly
scoped. If it is unrelated, isolate the requested change on an authorized base or ask about the
specific extra history before publishing.

Before pushing, confirm no operation is unfinished. If another writer could move HEAD,
push the reviewed commit ID to the explicit destination branch. Never push an unreviewed tip.
If a push fails, distinguish a stale branch from authentication, policy or network errors. Never escalate to a forced update automatically. If delivery is uncertain,
read the remote ref before retrying. Verify the published SHA on the destination. If the branch
advanced again, check ancestry before deciding whether publication failed.

Report the outcome, branch and short commit ID or PR link. Mention remaining work only when
it matters. Distinguish a local commit, a published branch, passing checks and a completed merge.
