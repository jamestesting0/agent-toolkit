---
name: ui-clarity
description: Design, draft, preview or refine layouts, controls, navigation, interface copy, UI mockups, bot messages and product walkthroughs. Use for “make this less cluttered”, “show me layout options”, UI drafts or interface polish. Skip inspection-only visual reviews.
---

# Make the task obvious

## Core invariants (non-negotiable)

- **Native-system fidelity first:** In an existing app, game or design system, inspect and reuse its real assets, fonts, shared controls, sounds, press animations and containers before writing anything new. Never invent parallel CSS/SVG/HTML substitutes, emoji icons or standalone panels when native surfaces exist.
- **“Draft” never means half-baked:** A UI draft or mockup stays separate from production files, never lower-craft or unauthentic. Never promote conceptual draft markup straight into product code.
- **Zero AI-slop copy or chrome:** Never ship meta/demo disclaimers (“Preview only”, “Try demo”, “Sample”, “No tokens spent”), internal system jargon (“resource released”), stacked duplicate headings/counts, card-in-card nesting, native `title` tooltips on obvious controls or raw internal URL hover previews unless explicitly requested.
- **Preserve working flows & inspect rendered pixels:** During refinement, preserve working separators, neighboring controls and approved specs; never ship a UI draft or edit without rendered inspection across the affected viewports (both mobile and desktop when both exist).

Start with the person, current object, decision, primary action and reported friction. Inspect the existing surface, reference captures and local conventions first. Preserve truth, permissions and user work first, then capabilities, readability and interaction. Simplify structure before styling and preserve distinctive product identity.

## Choose the scope

- **Explore (brand, visual direction or open-ended layout)** — show 2–3 genuinely distinct options with stable labels (A, B, C), realistic content and comparable dimensions *before* wiring into product files. Explain the trade-off and recommend one. Keep mockups separate from product code and mark illustrative vs. chosen details.
- **Preview an existing change** — use the actual rendering path, real assets and representative data. Check the closest established screen and project UI rules. Identify any placeholder elements explicitly so a preview cannot silently become a conflicting spec.
- **Refine (surgical polish)** — capture the troublesome state first. Fix the specific friction and sibling inconsistencies it exposes while preserving working layout structure, row separators and unrelated controls. Do not silently redesign working adjacent areas.
- **Design or redesign** — build hierarchy around the real job. Working tools need fast scanning, reading views need a comfortable measure, showcases must visibly demonstrate the real feature (not collapsed chrome). A visual reset still preserves user data and essential capabilities.

## Edit meaning before styling

Give every visible string a job: orientation, action, state, attribution, instruction or recovery where it affects decisions. Run a **subtraction pass** before finishing: cut duplicate titles, taglines, repeated counts, nearby paraphrases and filler promises; replace heavy bordered secondary pills with quiet borderless or icon controls where unmistakable.

- **Crisp labels & terminology:** Use direct verbs without repeating the container’s title (`Save` inside an `Edit Profile` dialog, not `Save Profile Edit`). Keep distinct destructive scopes unmistakable (`Reset appearance` vs. `Reset all data`). When renaming a concept or section, grep all user-facing strings across sibling views so old terms never linger.
- **Persistent, accessible meaning:** Keep essential meaning outside placeholders and hover. Use accessible names, consistent vocabulary and correct pluralization. Never run broad text replacements across stored values, historical quotes or identifiers.
- **Visual hierarchy & coherence:** Give the primary artifact space. Keep one clear primary action per view or step and visually demote secondary and destructive actions. Use grouping, typography and unified spacing scales before adding another card or badge. Keep one coherent icon family, matching semantic colors (success/win = green, destructive/ended = red), clear `:hover` and focus feedback (watch CSS specificity clobbering `:hover`) and cues beyond color.
- **Honest states:** Design useful empty, loading and failure states alongside filled states. Hide empty/unavailable disclosure controls before render rather than letting them vanish on click. Keep status, scope, unsaved edits, uncertainty and conflicts visible.

## Preserve the journey

Read [surface patterns](references/surfaces.md) for lists, editors, dialogs, messages, maps, responsive/mobile adaptation and walkthroughs. Trace shared components, CSS rules and persisted state before editing — consolidate duplicated surfaces instead of adding a competing variant.

- **Control continuity & symmetry:** Toggling a mode button in place must invert to its return action (`Back`), never morph into an unrelated action (`Download`). Compact or mini controls must preserve symmetric core operations (e.g., scrub + back/forward skip).
- **Mobile adaptation:** When desktop panels or modals become full-bleed on narrow screens, strip desktop drop shadows, backdrop dimming and floating-overlay assumptions that obscure captions or collide with controls.
- **Complete the check:** Inspect the rendered result at reading size across realistic long content, narrow mobile and desktop widths, and failure states. Re-read any approved preview/spec from disk after compaction so approved elements aren’t dropped. Stop when the requested friction is resolved and essential capabilities hold.
