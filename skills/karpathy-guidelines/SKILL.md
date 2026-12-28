---
name: karpathy-guidelines
description: Choose software architecture and implement, debug, refactor or test code inside a codebase. Use for “clean this up” or “make it easier to extend” in code. Skip OS/app administration (disk repair, app uninstalls) and review-only requests.
license: MIT
---

# Extended Karpathy Guidelines

## Core invariants (non-negotiable)

- **Reproduce before diagnosing:** Never attribute a bug to a cause or claim it is fixed by error-string resemblance alone. Reproduce first, inspect actual state/logs and rule out stale builds or caches; revert failed guesses instead of stacking patches.
- **Consolidate before duplicating:** Before adding another tab, renderer, handler or variant of an existing surface, check whether a shared mechanism already exists so long threads never fragment the codebase.
- **Sweep every caller across boundaries:** When changing a shared contract, DOM/HTML attribute, pagination/catalog, schema or input gesture, grep all callers across languages and `tests/` (including integration tests even if unrun locally) and preserve existing input ergonomics (e.g., mouse-wheel zoom alongside trackpad pan).
- **No circular oracles; verify the real boundary:** Never validate a fix against a circular oracle built on the same assumption. Test heuristics on realistic multi-item workspace data, check local test harnesses/containers before claiming a dependency is missing, and re-run formatters and targeted tests after the **final** edit.
- **Re-anchor after compaction:** Before implementing an approved spec or continuing after context compaction, re-read the exact approved plan/preview from disk so requirements never drift.

Choose the simplest design that delivers the required behavior and preserves existing guarantees. Consider how the next contributor will find, change, test and ship it.

## Work backwards from observable behavior

- Pick a representative case. What should the user or downstream caller observe? What must remain true if the operation fails? Decide how to distinguish success from a plausible wrong result before writing code.
- Trace that result back to the rule, data or boundary that controls it. Check the actual callers and the closest working example. Verify any supposed limitation empirically before designing around it.
- Treat a proposed cause as a hypothesis. Look for an observation that distinguishes the cause from competing hypotheses. If a fix attempt does not resolve the failure, revert the failed guess and isolate further instead of stacking speculative patches.

For example, a stale leaderboard can mean a missed update, a failed delivery or a deadline passing without a write. Check which occurred. A refresh on write cannot handle a deadline by itself. A timer may be unnecessary if every change already flows through a reliable update path.

## Choose a design

For a change to ownership, storage, compatibility or a boundary shared by multiple callers, use the [architecture guide](references/architecture.md). For a design question, recommend a design and explain why it fits. For routine edits, keep the reasoning local.

- Start with a direct change to the existing path. When there is a real choice, compare viable options on the same case. First rule out designs that break requirements or guarantees. Then weigh clarity, failure modes, runtime cost and the effort to change and verify each one. Investigate the uncertainty that could change the choice.
- Ask what would fail without each new layer, dependency, option, job or stored value. Omit speculative uses. If the goal is already met, show the evidence and avoid redundant changes.
- Keep a shared rule in one place. Keep independent behavior separate even when it looks similar. Check every affected caller — across all languages and entry points — before changing a shared contract.

Separate engineering choices from product requirements. If speeding up a query can keep results current via an index, choose it; if the only speedup weakens freshness or drops a product guarantee, explain the trade-off and ask before changing the guarantee.

## Keep the change easy to follow

- Use local conventions and names that reveal intent. Keep the main path easy to read. Extract a function when it names a distinct responsibility or keeps a rule consistent across callers.
- Explain non-obvious constraints and trade-offs in comments. Leave out change history and narration.
- Treat a reported bug as one example. Check sibling paths and alternate entry points for the same cause and a similar case that should behave differently. Fix the shared cause completely within scope — avoid partial 2-of-10 sweeps. Remove code your change made obsolete and leave unrelated cleanup alone.

Trace the main path aloud in domain terms. Collapse pass-through helpers that hide no policy. Make units, ownership and absent values clear in types or names. Follow language and repository idioms.

## Guards and error handling

Before adding a guard, fallback, retry, lock or timeout, identify a reachable state and the harm it causes.

- Validate external inputs at the boundary and enforce identity and permissions from trusted state, never client-supplied claims. Pass untrusted data through parameterized APIs rather than concatenating into commands, queries or paths. Inside, rely on established invariants.
- Consider impact as well as likelihood. Rare data loss can justify a safeguard. A state excluded by the caller’s contract does not.
- Catch the narrowest exception you can recover from, translate or usefully explain. Otherwise let it propagate. Never hide failure behind a silent default or report success before required work completes.
- When logging a failure, follow the existing logger and record operation, safe identifiers and actionable outcome once where the recovery decision is made. Avoid duplicate stack traces, credentials and raw user payloads.

## Dependency changes

Check installed versions, migration notes and affected calls. Look for pins in CI, containers and deployment scripts. Regenerate lockfiles with the project tool and inspect unexpected churn. Exercise the behavior most likely to break, including the oldest supported environment when relevant.

## Tests that earn their place

Follow project requirements. Prioritize gaps involving security, money or data integrity. For a wording-only change, inspect the result unless text is contractual or tests are required.

- Name the wrong result that would slip through today. Extend the smallest check that actually observes it. Use real boundaries (real DB/container harness, real delivery endpoint, real multi-item data) when a substitute would hide the failure.
- Derive expectations from requirements, verified examples or invariants. Label tests that merely preserve current behavior. Assert lasting effects instead of mock calls when persistence matters, and use values that distinguish precedence/overrides.
- For a bug fix, verify the regression test fails for the intended reason before the fix and passes afterward. If infeasible, explain the gap and use the strongest available check.
- For recurring regressions, use representative inputs and make failures easy to reproduce. Control time, randomness, I/O and shared state.

## Before finishing

- Knowing what you know now, would you still build it this way? Remove unnecessary branches, dead code and duplicated variants from your diff while keeping safeguards that address real failures.
- Exercise the original case through its normal entry point (and re-run formatters/linters + affected tests after the **last** edit). For a refactor, compare the same inputs before and after. Check affected callers and report any material limits on the evidence.
