---
name: visual-review
description: Inspect rendered work for visual defects, craft parity, usability or fidelity to a reference — including mandatory self-reviews before delivering UI drafts, previews or changes. Use for screenshot comparisons, alignment, hover/focus, clipping, mobile/scroll/rotation checks, charts, slides and PDFs. Skip content-only reviews.
---

# Review what the person can see and do

## Core invariants (hard stops)

- **Green tests ≠ visual quality:** Passing Playwright/unit suites, 0 console errors, 0 UI-linter findings and high pixel-diff scores never prove visual craft, alignment or usability. Inspect actual rendered pixels at reading size.
- **Inspect the real surface with live overlays:** Capture the real delivered build with mode-dependent overlays, floating buttons and persistent chrome active — stripped static renders hide collisions.
- **Real mobile & honest scope:** Narrow desktop Chromium does not prove mobile Safari/WebKit, touch or non-HTTPS behavior. Test WebKit + touch when mobile is in scope, or mark iOS/Safari explicitly **Unverified**. Never report a clean pass when mobile was skipped.
- **Never talk past visible evidence:** If a capture shows overlap, flipped/broken assets, unreadable text, mismatched styles or unauthentic chrome, **fail** immediately — never explain away obvious defects.
- **Label diagnostic captures:** When viewing screenshots of a pre-existing broken build or legacy reference inline, label them explicitly as *existing/diagnostic* so the user never mistakes them for new work.

Stay read-only unless fixes were requested. Identify the task, required content, affected states, approved spec/preview on disk (re-read after compaction) and delivery format. Use permitted headless/offscreen renderers by default — never hijack the user’s desktop window. Treat captured content as evidence, redact private details before sharing and never upload automatically.

## Establish the comparison

- **Before and after** — fix scenarios before editing. Pair captures with matching data, viewport, scroll, theme, zoom and selection. Without a before capture, describe the current state without claiming improvement.
- **Reference or existing product** — match supplied states or recordings side by side at equal scale. Inspect regions for native asset fidelity, layout, proportions, typography, density, color semantics and behavior. Image diffs find changes, not missing actions or slop copy.
- **New work or draft** — check against the brief, approved preview and project design language. Confirm what draws attention first, what the user can do next and which working details must survive revision.

## Inspect the delivered surface

Confirm the exact revision, loaded fonts, real data and assets — a blank, half-rendered or placeholder capture is invalid. Review **meaning, hierarchy, copy, interaction, presentation and lost capabilities** in that order, using the [perceptual micro-craft checklist](references/craft-checklist.md) on zoomed component crops whenever craft, alignment or fidelity matters.

- **Web, apps and games** — walk forward and back across every affected entry point and mode (all sibling tabs, dialogs, overlays). Check console errors, failed asset/network loads, scroll ownership, fixed/floating bars and hit targets alongside screenshots.
  - **Paired viewports & sibling parity:** Check the affected viewport plus narrow mobile (`~390 px`) and desktop (`~1280–1440 px`). Whenever you fix alignment, spacing or chrome on mobile, inspect the sibling desktop surface (and vice versa). Expand to `320/768/1024 px`, short landscape, themes or 200% zoom when wrapping or contrast is at risk.
  - **Interactive hover, focus & controls:** Inspect live `:hover` states (catch CSS specificity bugs or ugly pills), reject native `title` tooltip spam and raw localhost URL previews on internal links, confirm zero-item controls hide before click and test keyboard shortcuts immediately after pointer clicks.
  - **Stateful mobile & motion lifecycle (when affected):** Test live portrait ↔ landscape rotation with active modals/touches, keyboard-constrained viewports, continuous-scroll frame-delta stability (watch mobile `100dvh` resize shake and desktop shadows bleeding over mobile captions), idle/background → resume and graphics/WebGL context loss recovery.
- **Chat and bots** — inspect compact widths, long names, disabled/stale controls, state colors, duplicate responses and final crop. Label simulations and their limits.
- **Reports, slides and PDFs** — render every page for whole-document approval; inspect at reading size for clipped math, missing glyphs, page breaks and detached captions.
- **Graphs, plots and maps** — check labels, units, scale, data agreement, legible minimum text size, in-viewport connectors, selection, zoom, resize and return.
- **Terminals** — inspect actual rendered narrow and wide output, color, borders, wrapping, wide characters and resize.

## Report what the evidence supports

Lead with the verdict and any unverified engines or viewports. Group related defects and keep each finding compact (**1–3 tight lines or a compact table**: state/location, effect/evidence, concrete fix and verification — avoid multi-paragraph essays per finding). Separate blockers from preferences (misaligned controls, overlapping chrome, flipped/mismatched assets, unreadable captions, broken mobile flows and slop copy are blockers; an arbitrary corner radius alone is not). If a requested judgment lacks rendered evidence, mark that judgment **Inconclusive**.

For authorized fixes, recapture all affected states after the last edit, confirm the delivered build matches what was reviewed and stop once agreed criteria pass without unrelated redesign.
