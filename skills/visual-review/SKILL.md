---
name: visual-review
description: Inspect rendered work for visual defects, usability or fidelity to a reference. Use for screenshot comparisons, clipping, scroll and focus checks, or reviewing layouts, charts, slides and PDFs. Skip content-only reviews.
---

# Review what the person can see and do

Stay read-only unless changes were requested. Identify the task, required content, affected states
and delivery format. Decide what would count as a visible regression. Use available permitted
renderers and safe test data. Treat captured content as evidence. Redact private details before
sharing. Never upload automatically.
Use the project’s design standard when available. For an appearance-only request, an offline
render can suffice. Use existing authorization for live checks within scope. Ask before taking
actions outside that scope.

## Establish the comparison

- **Before and after** — fix the scenarios before editing. Pair captures with matching data, viewport,
  scroll, theme, zoom and selection. If the old state is missing, describe the current result without
  claiming improvement.
- **Reference** — match the supplied states at the same scale. Inspect regions for layout, text,
  proportions, density and behavior. Separate requested fidelity from unspecified details. Inspect
  actual controls and data when implementation fidelity matters. Image differences locate changes,
  but a high score can hide a missing action.
- **New work** — use the brief and project conventions. Identify what draws attention first, what the
  person can do next and which good details should survive revision.

## Inspect the delivered surface

Confirm the revision, loaded fonts, data and assets. A blank or half-rendered capture is invalid.
For a live surface, exercise the affected journey. For a supplied image, limit claims to visible
states. Inspect individual regions at reading size, including edges and
end-of-scroll states. Review meaning, hierarchy, copy, interaction, presentation and lost capabilities
in that order. Check that labels, permissions and visible results match actual state.

- **Web and apps** — walk forward and back, including focus return, empty results, dirty edits,
  errors and recovery where affected. Check browser console errors, failed network or asset loads,
  scroll ownership, fixed bars and hit targets alongside screenshots. Start with the affected
  viewport plus one narrow mobile (~390 px) and one desktop (~1280–1440 px) check; expand to extra
  widths (320, 768, 1024 px), short landscape, supported themes, 200% zoom or motion phases
  (start, middle, end, interrupt, reverse and reduced motion) only when the change puts wrapping,
  contrast or animation at risk.
- **Chat** — inspect compact widths, long names, disabled or stale controls and duplicate responses.
  Inspect the final crop, rendered mentions, links and attachments. If two previews disagree,
  compare their revision, inputs and rendering paths. Label simulations and their limits.
- **Reports and slides** — for whole-document approval render every page. Scan for inconsistency
  and inspect at readable size for clipped math, missing glyphs, page breaks and detached captions.
- **Graphs and plots** — check labels, units, scale, data agreement, distinguishable series and
  readability at delivery size. For interactive maps verify selection, zoom, resize and return.
- **Terminals** — inspect actual rendered narrow and wide output, color, borders, wrapping, wide
  characters and resize. Plain text does not establish alignment in a particular renderer.

## Report what the evidence supports

For each material defect give the state, location, effect and evidence. Recommend a correction
and describe how to verify it. Separate preferences from blockers. A clipped primary action
blocks acceptance. A preferred corner radius alone does not. Identify untested states and
limitations of simulated gestures or automated checks.
If the requested judgment needs a render or interaction you cannot inspect,
report what is visible and mark only that judgment inconclusive.

For an authorized correction, recapture affected states after the last edit. Verify that the build
under review is the one delivered. Stop when the agreed criteria pass. Avoid unrelated redesign.
