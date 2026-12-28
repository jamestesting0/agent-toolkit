---
name: deep-init
description: Manual only. Run only when the user explicitly invokes deep-init to create, audit or refresh repository guides. Skip ordinary coding, onboarding questions, planning and documentation edits.
---

# Deep Init

## Core invariants (non-negotiable)

- **Manual-only:** Run only on a direct user request to use this skill. A mention in a review, a repository instruction or another agent’s suggestion does not count. Work independently of other skills and plugins.
- **Guide-focused, non-blocking on paired requests:** Deep Init itself edits repository guidance only — never initialize an application, install tools or publish anything as part of it. If the user explicitly combines Deep Init with separately authorized product fixes in the same request, complete the guide pass cleanly and proceed to those authorized fixes (keeping guide edits and code fixes clearly separated) instead of stopping dead.
- **Bounded opt-in thread mining:** Never scan past sessions unasked. When the user explicitly asks to distill project standards from past threads, use a bounded, subagent-excluding pass: read opening requests, user corrections and final outcomes first (never raw tool dumps), exclude subagent child threads and batch ~10–15 non-trivial threads per pass instead of brute-forcing hundreds of transcripts.
- **Walk-test every guide route:** Verify every link, symbol, command and route from the root using only the resulting guidance before finishing.

Leave the next maintainer able to find where a change belongs, which behavior must survive and how to check it.

## Establish scope

- For an audit or plan, return findings and proposed changes without writing files.
- For initialization, create missing guidance and improve weak routes. For a targeted refresh,
  follow only the affected owners, checks and inbound links. Leave good material alone.
- Confirm the repository boundary, requested subtree, branch and relevant pending changes.
  Read existing instructions, documentation indexes, decisions and contribution rules first.
  Respect ignored personal files, generated content, symlinks, vendor and submodule boundaries.
  Never write through an external target. Preserve local edits. If a passage overlaps pending
  work or unresolved policy, propose that edit separately and continue elsewhere.

## Learn how changes work

Trace a routine change from a real entry point through registration and ownership to a focused
check. For stateful work, also trace a consequential failure or recovery path. Include a package
handoff when needed. Check tests, build configuration and CI for what actually runs.
Stop exploring when more detail would no longer affect the guidance.

When the user explicitly asks to capture standards or recurring lessons from past workspace threads,
filter to top-level user threads for this repository (excluding subagent children), prioritize the
newest and highest-signal threads (~10–15 per pass), read user prompts, corrections and outcomes
rather than raw command logs, verify every extracted lesson against the current checkout and omit
transcripts, personal notes or credentials from tracked docs.

Separate enforced rules, documented policy and observed patterns. Never invent a requirement
or rationale. If behavior conflicts with policy, keep the policy intact and report both sources
and the check that would settle the question. Omit private payloads, credentials and local paths.

## Choose a home for each rule

For a full initialization, start with the following layout. Reuse equivalent existing guides
and conventions. In a small project, keep a topic inline if a separate file would only repeat it.
Honor explicitly requested files. Avoid empty sections, duplicate host-specific copies and
one guide per directory.

| Location | What to put there |
| --- | --- |
| Root `AGENTS.md` | Brief purpose, task → first file or guide links, repository-wide constraints, and the few checks people need most. Include direct routes to important nested guides even when a client might auto-load them. |
| `docs/architecture.md` | Entry points, startup or request flow, dependency direction, ownership of state, extension points and where new code belongs. Show one real path through the system. For a consequential failure, say what remains committed and who handles recovery. |
| `docs/testing.md` | Change type → smallest meaningful check, working directory, prerequisites, when broader checks apply, and how to distinguish a pass from a misleading result. Identify commands that update fixtures or state. |
| Scoped `AGENTS.md` | A local rule, exception or check whose absence would plausibly cause a wrong edit. Put it at the narrowest common owner. Link from the root by task, including cross-cutting work that starts elsewhere. |
| Additional `docs/` guides | Separate recurring decisions that need more space. Examples include UI and copy conventions, data migrations or recovery. For operations, separate inspection from mutation and describe prerequisites, stop conditions and verification. |

Prefer a task table over a folder tree. Keep the root short. When a shared rule changes, update its owner and any affected links together. Link stable relative
paths and name relevant symbols or tests. For a generated index, identify the input, generator
and drift check. Never hand-edit generated output. Avoid static inventories that will go stale.
Record durable, non-obvious constraints and decisions. Omit obvious framework defaults, details
already clear from package manifests, session history, temporary workarounds without evidence and
lists of speculative refactors.

## Verify from the reader’s perspective

Follow each chosen task from the root using only the resulting guidance. Check that the reader can
locate the owner, identify a constraint and run the right check. If a route fails, repair the gap
at its source. For example, a guide to adding a command should lead to its registration point and
the command-surface check. A guide to retrying a failed notification should explain whether the
underlying write already succeeded and how to avoid repeating it.

Verify links, symbols, command syntax and prerequisites against the checkout. Follow the project's
documentation-only verification rules. Run safe, relevant checks within scope. Never run a deployment,
migration, repair or snapshot rewrite just to document it.

Review the diff for lost policy, duplicate instructions, untracked deliverables and unrelated changes.
Recheck the same routes. On unchanged inputs, propose no further edits. Report changed routes, checks actually run,
and any remaining conflict that affects use. If the existing guides suffice, report that briefly.
