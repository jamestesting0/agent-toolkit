---
name: garden-codebase
description: Manual only. Run only when the user explicitly invokes garden-codebase to audit, harden, tidy or revamp a repository, encode a recurring bug into a guardrail, or (when asked) mine past sessions for repo lessons. Skip ordinary features, bug fixes, guide rewrites and PR reviews.
---

# Garden Codebase

## Core invariants (non-negotiable)

- **Manual-only:** Run only on a direct user request to use this skill. A mention in a review, a repository instruction or another agent’s suggestion does not count. Work independently of other skills and plugins.
- **Audit first; pin before moving:** Audit mode is read-only on tracked files. Before restructuring or moving code, inventory external contracts and pin observable behavior with isolated tests (lint/type-checks/mock echoes are not pins).
- **Build-graph proof before any deletion:** Never propose or delete source files, headers, assets or directories from archive/link lists or guesses alone — verify compiler depfiles, relative includes, build definitions, test fixtures, scripts and dynamic references first.
- **Opt-in session mining only:** Discover or read past threads/sessions **only** when the user explicitly asks, using the incremental ledger in [Session ledger](references/session-ledger.md).

Turn a messy repository into one that is clear, maintainable and hard for future contributors or
agents to degrade — or keep a healthy one from drifting — using the lightest structure and checks
that fit its size and stakes. Leaving well-matched code alone is a valid result.

## Match scope and authorization

- **Audit** (default): read-only on tracked files. Diagnose the highest-leverage improvements and
  wait before editing code or tooling.
- **Harden and tidy:** add proportionate automated checks or ratchets, remove verified dead weight
  or tracked clutter, and fix small preventive hazards. Pause before broad refactors.
- **Revamp:** redesign messy layout or architecture in small, verified waves. Propose the target
  shape and wave order first unless the user explicitly asked for an end-to-end rewrite without a
  checkpoint.
- **Encode a lesson:** skip full-repo scanning. Trace the reported failure and sibling paths, add
  the strongest practical guardrail and stop.
- **Past sessions (opt-in only):** discover or read past threads/sessions **only** when the user
  explicitly asks (standalone or alongside any mode above). Never scan past sessions unasked.

Confirm the repository root, requested subtree, branch and pending local changes first. On large or
multi-component repositories, scope to the requested or active area first. Preserve unrelated dirty
work, ignored files and generated artifacts; if pending local edits overlap files you need to
restructure, pause to checkpoint or confirm before modifying them.

## Calibrate to the repository

Understand the repository before choosing any target shape or check:

- **Kind and stakes:** service, library, CLI, script collection, research code or prototype. Judge
  issues by what actually hurts when it breaks (data loss, outages, silent wrong results, slow
  change or wasted effort), not by generic rules.
- **Ownership:** separate tracked, owned source from vendored, upstream-synced, generated and local
  tool directories. Never rewrite upstream or vendored code.
- **Idioms and density:** respect deliberate conventions. Flat hot paths, numerical code, lookup
  tables, parallel experiments or standalone scripts are not defects merely because they are long or
  unlayered.
- **Feedback loop:** build on the tools and checks the project already uses. Do not add CI
  pipelines, package managers or heavy dependencies unless asked.

## What good looks like

Use these properties as the north star, scaled to what the repository actually needs:

- **Navigable, clean repository:** the folder tree shows what the system does at a glance. Keep
  tiny projects flat; as directories crowd, group code that changes together by domain or feature.
  Separate runtime source, tests, scripts, config and disposable artifacts. Avoid overcrowded
  junk-drawer folders (bloated roots, catch-all `utils`/`helpers`), pointless deep nesting and
  catch-all re-export barrels. Track only durable assets in version control — keep one-time plans,
  scratch reports, throwaway scripts, local notes and caches untracked and ignored. Keep file and
  symbol naming consistent and role-revealing.
- **Clear ownership and one-way dependencies:** each piece of state and business rule has one home
  (no competing sources of truth); modules depend downward without cycles.
- **Thin shells, pure cores:** external boundaries (UI, HTTP, CLI, storage, files) parse, validate,
  enforce auth/permissions and translate errors once; core logic stays plain and testable on
  trusted data shapes.
- **Clean data shapes and narrow APIs:** represent valid states cleanly so illegal combinations and
  nuance-heavy traps are hard or impossible to construct.
- **One canonical path:** no competing legacy paths, dead wrappers or copy-pasted variants, so the
  easiest pattern for the next contributor to copy is the right one.
- **Fast, mechanical verification:** core behavior can be checked quickly offline, and structural
  rules are enforced automatically instead of living only in memory or prose.

Prefer deep modules (simple interfaces hiding real work) over shallow pass-through wrappers, and
keep independent code separate even when it looks similar — duplication is cheaper than the wrong
abstraction. Success means lower reader load and fewer files touched for a routine change.

## Diagnose from evidence

For a targeted lesson, trace the reported failure and sibling paths directly and skip the scan.

1. **Past sessions (only when asked):** when explicitly requested, follow
   [Session ledger](references/session-ledger.md) to scan only new or grown workspace threads and
   update `.local/garden-codebase/`. If `.local/garden-codebase/patterns.md` already exists from a
   prior requested run, read it to respect standing decisions without scanning new sessions, and
   verify any cited code against the current checkout.
2. **Verification health:** run fast checks. Note whether core behavior can be verified reliably
   offline without touching live external state, and spot installed tools not wired into any check
   command. Leave pure speed profiling to `optimize`.
3. **Change history:** when version history exists, inspect the most frequently changed owned files
   and read their recent commit messages directly rather than grepping for "fix", since hardening
   commits often describe outcomes instead.
4. **Layout, tracking and code signals:** inspect owned paths against the properties above —
   directory crowding, tracked clutter or missing ignore rules, orphaned/backup files, god modules
   mixing I/O with domain logic, hidden global mutable state, swallowed or silent errors, leaked or
   unbounded resources, trust-boundary gaps (hardcoded secrets, unvalidated external input, missing
   backend auth/permission checks), load-time side effects, orphaned suppressions, fragile build or
   dependency hygiene, and config or guide drift.
5. **Prose vs. enforcement:** spot rules kept only in repository guides that can be enforced
   mechanically instead, plus stale inventories that add noise. Leave guide rewrites to `deep-init`.
6. **Copy risk:** inspect the most fragile or heavily changed owned files and ask what bad pattern
   the next contributor or agent would copy from them.

Verify every candidate finding against actual control flow, build/include graphs and existing
ignores or comments before reporting it or enabling a rule. Drop false positives and deliberate
behavior.

## Choose the strongest proportionate lever

Keep only work whose payoff beats its upkeep. Prefer the highest practical rung:

1. **Unrepresentable state** — types, schemas, immutable defaults or APIs that cannot be misused.
2. **Automated check** — compiler, linter, boundary, schema or local pre-flight check (in CI if
   used).
3. **Canonical path** — one shared helper or module so the right choice is shortest to copy.
4. **Targeted contract or regression test** — fast deterministic check on observable behavior.
5. **Brief written guidance** — last resort only for genuine judgment calls.

Make custom check failures self-correcting: state what failed, why it matters and the exact fix or
canonical path. Trim redundant prose from a repository guide only *after* its replacement check is
wired and verified, keeping exceptions, rationale and links intact.

## Execute safely and verify

- **Inventory external contracts and pin behavior first:** before moving files or rewriting code,
  identify external entry points (launch scripts, CLI commands, API payload shapes, existing
  databases or config files) and pin observable behavior with isolated tests using temporary state
  and stubbed external I/O. Lint, type-checking and mock-echo tests are not a pin.
- **Prove dead weight before removing it:** for every file or directory slated for removal, confirm
  zero references across compiler depfiles (`.d`), relative includes (`../`), build scripts, test
  fixtures, dynamic loaders and launch/packaging scripts — never trust archive link lists alone.
- **Separate structure from bug fixes:** never run unsafe autofixes or whole-repo reformatting.
  Keep structural waves behavior-preserving; fix discovered defects explicitly with regression
  tests rather than silently changing semantics mid-refactor.
- **Revamp in small, working waves:** design the target directory, module and data shape first, then
  migrate one coherent slice at a time while keeping pins green after every wave. Subtract dead
  weight and orphaned files before adding structure. When moving files, update code imports, string
  paths, build/test configs and launch scripts in the same wave. Keep thin launchers where external
  callers depend on an entry point, and delete superseded internal paths in the same wave.
- **Ratchet remaining debt:** when full rewrites are not warranted yet, baseline existing violations
  so checks stay green today while blocking new violations and shrinking as files improve. Never add
  fake suppression comments or weaken existing checks.
- **Stay disciplined:** never chase a cleanliness score, churn stable code for style alone, add
  speculative abstractions or hide failures behind broad catch blocks. Untrack or remove only
  clearly disposable or verified-unused clutter (with matching ignore rules); when it is uncertain
  whether a file, script or document should stay tracked, stay local or be deleted, leave it
  untouched and ask. Ask before breaking public or persisted contracts.

For an audit, return the highest-leverage findings (typically up to five, fewer or none when
appropriate) grouped into target improvements, checks to add and safe cleanups, plus what was left
alone — and, if a revamp is planned, the proposed target shape and wave order (and thread counts
when session mining was requested). For changes, prove every new check fails on a minimal bad input
in the repository's real check command, run affected tests, update `.local/garden-codebase/patterns.md`
if it tracks a resolved pattern and verify the reshaped code reduced complexity and reader load.
