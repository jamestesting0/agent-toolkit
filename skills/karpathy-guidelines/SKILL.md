---
name: karpathy-guidelines
description: Choose software architecture and implement, debug, refactor or test code. Use for “clean this up” or “make it easier to extend” in a codebase. Skip review-only requests.
license: MIT
---

# Extended Karpathy Guidelines

Choose the simplest design that delivers the required behavior and preserves existing guarantees.
Consider how the next contributor will find, change, test, and ship it.

## Work backwards from observable behavior

- Pick a representative case. What should the user or downstream caller observe? What must remain true if
  the operation fails? Decide how to distinguish success from a plausible wrong result before writing code.
- Trace that result back to the rule, data, or boundary that controls it. Check the actual callers and the
  closest working example. Verify any supposed limitation before designing around it.
- Treat a proposed cause as a hypothesis. For a bug, reproduce the failure and inspect actual logs,
  stack traces or runtime state before editing; rule out stale builds, caches or environment
  mismatches first. Look for an observation that distinguishes the cause from competing hypotheses.
  If a fix attempt does not resolve the failure, revert the failed guess and isolate further instead
  of stacking speculative patches.

For example, a stale leaderboard can mean a missed update, a failed delivery, or a deadline passing without
a write. Check which occurred. A refresh on write cannot handle a deadline by itself. A timer may be
unnecessary if every change already flows through a reliable update path.

## Choose a design

For a change to ownership, storage, compatibility or a boundary shared by multiple callers, use the
[architecture guide](references/architecture.md). For a design question, recommend a design and
explain why it fits. For routine edits, keep the reasoning local.

- Start with a direct change to the existing path. When there is a real choice, compare viable options on the
  same case. First rule out designs that break requirements or guarantees. Then weigh clarity, failure modes,
  runtime cost, and the effort to change and verify each one. Investigate the uncertainty that could change the choice.
- Ask what would fail without each new layer, dependency, option, job, or stored value. Omit speculative uses.
  If the goal is already met, show the evidence and avoid redundant changes.
- Keep a shared rule in one place. Keep independent behavior separate even when it looks similar. Check every
  affected caller before changing a shared contract.

Separate engineering choices from product requirements. For example, when speeding up a leaderboard,
check its freshness requirements and measure the slow query. If an index meets the target
while keeping results current, choose it. If the only viable speedup would show stale rankings, explain
the expected delay and ask whether that is acceptable before changing the guarantee.

If one kind of post needs its ID saved, see whether the existing publisher can return the delivered message.
The caller can record the ID without duplicating formatting, delivery, or error handling.

## Keep the change easy to follow

- Use local conventions and names that reveal intent. Keep the main path easy to read. Extract a function
  when it names a distinct responsibility or keeps a rule consistent across callers.
- Explain non-obvious constraints and trade-offs in comments. Leave out change history and narration.
- Treat a reported bug as one example. Check sibling paths for the same cause and a similar case
  that should behave differently. Fix the shared cause within scope. Remove code your change made
  obsolete and leave unrelated cleanup alone.

Trace the main path aloud in domain terms. If a reader has to follow a string of pass-through helpers,
collapse the ones that hide no policy. If a function mixes deciding what should happen with delivering
it, separate the decision when callers need it independently. Make units, ownership and absent values
clear in the types or names. Follow the language and repository idioms.

## Guards and error handling

Before adding a guard, fallback, retry, lock, or timeout, identify a reachable state and the harm it causes.

- Validate external inputs at the boundary and enforce identity and permissions from trusted state,
  never client-supplied claims. Pass untrusted data through parameterized APIs rather than
  concatenating it into commands, queries or paths. Inside, rely on established invariants. Repeat a
  check when a caller bypasses the boundary, state can change, or a critical operation needs
  independent protection.
- Consider impact as well as likelihood. Rare data loss can justify a safeguard. A state excluded by the
  caller's contract does not.
- Catch the narrowest exception you can recover from, translate, or usefully explain. Otherwise let it
  propagate. Never hide failure behind a silent default or report success before required work completes.
- When a failure needs a log, follow the existing logger and record the operation, safe identifiers
  and actionable outcome once where the recovery decision is made. Avoid duplicate stack traces,
  credentials and raw user payloads.

## Dependency changes

Check the installed version, migration notes and affected calls. Look for pins in CI, containers
and deployment scripts. Regenerate lockfiles with the project tool and inspect unexpected churn.
Exercise the behavior most likely to break, including the oldest supported environment when relevant.

## Tests that earn their place

Follow project requirements. Prioritize gaps involving security, money or data integrity. For a
wording-only change, inspect the result unless the text is contractual or tests are required.

- Name the wrong result that would slip through today. Extend the smallest check that can actually observe it.
  Use real boundaries when a substitute would hide the failure.
- Derive expectations from requirements, verified examples, or invariants. Label tests that merely preserve
  current behavior. A correct rewrite should still pass unless the implementation detail is itself contractual.
- In the publisher example, check that the saved ID belongs to the delivered post. Checking that a save method
  was called would miss a wrong ID.
- Make test values distinguish the choices. An override equal to its fallback cannot catch wrong precedence.
  Assert lasting effects instead of mock calls when persistence matters.
- For a bug fix, verify the regression test fails for the intended reason before the fix and passes
  afterward. If that is infeasible, explain the gap and use the strongest available check.
- For recurring regressions, use representative inputs and make failures easy to reproduce. Weigh the added
  protection against runtime, flakiness, and upkeep. Control time, randomness, I/O, and shared state.

## Keep everyday work fast

Follow a likely next change. Can a contributor find the rule, edit it once and verify it locally?
Avoid adding setup or expensive fixtures to unrelated paths. When speed is the actual task, use
representative measurements to locate the constraint and verify the end-to-end effect.

## Before finishing

- Knowing what you know now, would you still build it this way? Remove unnecessary branches and layers from
  your diff. Keep safeguards that address real failures.
- Exercise the original case through its normal entry point when practical. For a refactor, compare the same
  inputs before and after. Check affected callers and report any material limits on the evidence.
