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

Works on Windows, macOS and Linux with one Python script: reversible links or copies, automatic conflict backups, and `./agent-toolkit update` to sync added or retired skills without touching your own.

## Everyday skills

Installed into shared discovery. Describe the outcome you want and the agent applies the matching skill automatically.

### Understand and decide

#### [Research](skills/research/SKILL.md)
- Maps competing approaches across primary sources, papers, specs and polished implementations to build deep technical understanding before choosing or building.
- Extracts the non-obvious craft behind strong works (representations, invariants, edge cases and evaluation setups), stress-tests claims under matched conditions, and synthesizes what to adopt, adapt or leave behind.

#### [Explain Clearly](skills/explain-clearly/SKILL.md)
- Answers first in the reader's terms, defines concepts by behavior before naming the jargon, and traces one worked example instead of narrating line by line.
- Verifies multi-step arithmetic independently from the original inputs and picks the trace, table or diagram that makes the relationship visible.

### Build and improve

#### [Karpathy Guidelines](skills/karpathy-guidelines/SKILL.md)
- Works backward from observable behavior and failure invariants before writing code, stripping speculative layers and pass-through helpers.
- Checks sibling paths for the shared root cause, and verifies regression tests fail before the fix and assert lasting effects rather than mock calls.

#### [Optimize](skills/optimize/SKILL.md)
- Questions the whole workflow or approach before tuning individual steps: cuts unnecessary work, separates deterministic checks from judgment, and automates only after simplifying.
- Measures waiting, rework and bottlenecks under matched workloads, and backs out any change whose end-to-end gain vanishes or breaks a guarantee.

#### [UI Clarity](skills/ui-clarity/SKILL.md)
- Preserves user data, permissions and working flows before styling, giving every visible label, status and error message a concrete job.
- Enforces real surface details across lists, editors, dialogs and async flows: keeping filters on Back, protecting dirty edits after failures, separating pending from saved state, and returning keyboard focus cleanly.

### Verify and ship

#### [Visual Review](skills/visual-review/SKILL.md)
- Inspects real rendered captures at reading size across 320 to 1440 px viewports, themes, 200% zoom and interrupted motion instead of trusting code or pixel-diff scores.
- Rejects blank or half-rendered frames, walks live journeys forward and back, and separates ship blockers from style preferences.

#### [Review Work](skills/review-work/SKILL.md)
- Treats every proposed fix as a hypothesis and tries to disprove its own blockers against real callers, write predicates and cleanup paths before raising them.
- Catches green tests that still let broken writes slip through, and bounds independent review loops so they converge.

#### [Git Master](skills/git-master/SKILL.md)
- Isolates mixed-ownership diffs without stashing or clobbering unrelated local edits, and audits the full outgoing commit range before pushing the exact reviewed SHA.
- Handles stacked PRs, squash-merged bases, CI checks and merge readiness while respecting explicit holds.

## Manual commands

Kept in host-private directories so they never fire on their own. Invoke them explicitly as `$name` in Codex, `/name` in Claude Code and Cursor, or by path in Antigravity ([setup guide](INSTALL.md#manual-commands)).

#### [Deep Init](manual/deep-init/SKILL.md)
- Traces real entry points, state owners and recovery paths into compact task-indexed `AGENTS.md` and scoped docs, separating enforced rules from observed patterns.
- Walk-tests every route from the root using only the guides it wrote, fixing navigation gaps before finishing.

#### [Garden Codebase](manual/garden-codebase/SKILL.md)
- Inventories external contracts and pins behavior with isolated tests before reorganizing crowded folders or messy architecture in small, working waves.
- Encodes recurring bugs up an enforcement ladder (types and schemas, automated checks and ratchets, canonical helpers, tests, and prose last) and cleans tracked clutter without guessing on uncertain files.
- Mines past agent sessions only when explicitly asked, tracking analyzed threads incrementally in a gitignored `.local/garden-codebase/` ledger.

#### [Polish Loop](manual/polish-loop/SKILL.md)
- Drives the real product interactively first across empty, slow, messy-input and recovery states instead of writing synthetic harnesses up front, and refuses to edit blindly when verification is blocked.
- Captures before-and-after proof on rebuilt artifacts across reversible rounds, stops on diminishing returns, and forbids cosmetic masking, numeric polish scores or demo-only regressions.

---

[Installation & manual commands](INSTALL.md) · [Update or uninstall](INSTALL.md#update-or-remove) · [Personal instructions](instructions/AGENTS.md) · [Sources](SOURCES.md)
