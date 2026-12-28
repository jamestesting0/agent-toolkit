<h1 align="center">Agent Toolkit</h1>

<p align="center">
  <strong>Spend less time supervising your coding agent.</strong><br>
  Eight everyday skills and three on-demand workflows for Codex, Claude Code, Antigravity and Cursor.
</p>

<p align="center">
  <a href="#quick-start">Quick start</a> ·
  <a href="#everyday-skills">Everyday skills</a> ·
  <a href="#manual-commands">Manual commands</a> ·
  <a href="INSTALL.md">Installation guide</a>
</p>

## Quick start

Paste this into your coding agent, then start a fresh session.

```text
Install the default skills from https://github.com/jamestesting0/agent-toolkit
for the agent I'm using now. Clone or reuse the repo outside my project.
Follow INSTALL.md. Preview first and ask before replacing existing files.
Keep my personal instructions intact. Verify the install and report the location.
```

Works on Windows, macOS and Linux with one Python script: reversible links or copies, automatic conflict backups, in-place selection updates, and self-updating `./agent-toolkit update` to sync added or retired skills without touching your own.

## Everyday skills

Installed into shared discovery. Describe the outcome you want and the agent applies the matching skill automatically.

### Understand and decide

#### [Research](skills/research/SKILL.md)
- Checks local ground truth and empirical limits first, then maps competing approaches across primary sources, papers, specs and polished implementations before choosing or building.
- Extracts the non-obvious craft behind strong works (representations, invariants, edge cases and evaluation setups), stress-tests claims under matched conditions, and synthesizes what to adopt, adapt or leave behind.

#### [Explain Clearly](skills/explain-clearly/SKILL.md)
- Answers first in the reader's terms, defines concepts by behavior before naming the jargon, and traces one worked example instead of narrating line by line.
- Grounds claims in source/thread evidence, verifies multi-step arithmetic independently from original inputs, and picks the trace, table or diagram that makes the relationship visible.

### Build and improve

#### [Karpathy Guidelines](skills/karpathy-guidelines/SKILL.md)
- Reproduces before diagnosing, consolidates shared mechanisms before duplicating surfaces, and sweeps all cross-language and integration callers before changing contracts.
- Rejects circular oracles, verifies regression tests fail before the fix and assert lasting effects on real boundaries, and re-runs formatters and affected checks after the final edit.

#### [Optimize](skills/optimize/SKILL.md)
- Profiles end-to-end user journeys on realistic populated data before touching microbenchmarks, forbids proxy-metric substitution, and audits uncovered scope on zero-gain checklists before packaging.
- Rethinks clumsy workflows from zero base, reuses persistent incremental build trees, and backs out any change whose end-to-end gain vanishes or breaks a guarantee.

#### [UI Clarity](skills/ui-clarity/SKILL.md)
- Enforces native-system and asset fidelity first, treats UI drafts as high-craft rather than placeholder slop, and strips meta/demo disclaimers, native tooltips and stacked chrome before shipping.
- Preserves working flows, spatial button-slot continuity, hover/focus polish and full-bleed mobile adaptation across lists, editors, dialogs, graphs and walkthroughs.

### Verify and ship

#### [Visual Review](skills/visual-review/SKILL.md)
- Treats green browser tests and zero linter findings as insufficient for visual craft; inspects zoomed component pixels, live overlays, alignment, icon-family parity, hover states and paired desktop/mobile views.
- Tests real mobile engines, rotation, continuous scroll stability and graphics recovery (or marks untested engines explicitly unverified), and labels diagnostic captures of pre-existing builds clearly.

#### [Review Work](skills/review-work/SKILL.md)
- Never turns a review into unasked edits, challenges every proposed fix and peer bug claim against ground truth, and refuses to rubber-stamp `Pass` when real user journeys or target environments were skipped.
- Catches green tests that hide real-boundary failures and bounds independent review loops and model fallbacks cleanly.

#### [Git Master](skills/git-master/SKILL.md)
- Isolates mixed-ownership diffs without stashing or clobbering unrelated local edits, re-verifies after the final edit, and audits the full outgoing commit range before pushing the exact reviewed SHA.
- Handles stacked PRs, squash-merged bases, CI checks and merge readiness while respecting explicit holds.

## Manual commands

Kept in host-private directories so they never fire on their own. Invoke them explicitly as `$name` in Codex, or `/name` in Claude Code, Antigravity and Cursor ([setup guide](INSTALL.md#manual-commands)).

#### [Deep Init](manual/deep-init/SKILL.md)
- Traces real entry points, state owners and recovery paths into compact task-indexed `AGENTS.md` and scoped docs, walk-testing every route from the root before finishing.
- Supports bounded, subagent-excluding opt-in thread mining when explicitly asked to capture repo standards, without blocking separately authorized fixes paired in the same request.

#### [Garden Codebase](manual/garden-codebase/SKILL.md)
- Inventories external contracts, pins behavior with isolated tests, and requires build-graph/compiler-dependency proof before proposing or deleting files in small, working waves.
- Encodes recurring bugs up an enforcement ladder (types and schemas, automated checks and ratchets, canonical helpers, tests, and prose last) and tracks opt-in past-session lessons in a gitignored `.local/garden-codebase/` ledger.

#### [Polish Loop](manual/polish-loop/SKILL.md)
- Confirms the surface uses real native assets and drives the product interactively first across empty, slow, messy-input and recovery states instead of writing synthetic harnesses up front.
- Enforces a real-user domain-completeness and micro-craft bar across reversible rounds, protects working sibling views, and forbids cosmetic masking or numeric polish scores.

---

[Installation & manual commands](INSTALL.md) · [Update or uninstall](INSTALL.md#update-or-remove) · [Personal instructions](instructions/AGENTS.md) · [Sources](SOURCES.md)
