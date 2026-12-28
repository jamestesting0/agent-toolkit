---
name: ui-clarity
description: Design, draft, preview or refine layouts, controls, navigation, interface copy, UI mockups, bot messages and product walkthroughs. Use for “make this less cluttered”, “show me layout options”, UI drafts or interface polish. Skip inspection-only visual reviews.
---

# Make the task obvious

## Core invariants (non-negotiable)

- **Native-system fidelity first:** In an existing app, game or design system, inspect and reuse its real assets, fonts, shared controls, sounds, press animations and containers before writing anything new. Never invent parallel CSS/SVG/HTML substitutes, emoji icons or standalone panels when native surfaces exist.
- **“Draft” never means half-baked:** A UI draft or mockup stays separate from production files, never lower-craft or unauthentic. Never promote conceptual draft markup straight into product code.
- **Zero AI-slop copy or ornament:** Never ship meta/demo disclaimers (“Preview only”, “Try demo”, “Sample”, “No tokens spent”), internal system jargon (“resource released”), stacked duplicate headings/counts, card-in-card nesting, native `title` tooltips on obvious controls, raw internal URL hover previews, or unrequested template ornament (decorative gradients, glowing text, pulsing status dots, all-caps eyebrow tags above every heading, trailing `→` text arrows) unless explicitly requested or native to the product.
- **Preserve working flows & inspect rendered pixels:** During refinement, preserve working separators, neighboring controls and approved specs; never ship a UI draft or edit without rendered inspection across the affected viewports (both mobile and desktop when both exist).

Start with the person, current object, decision, primary action and reported friction. Inspect the existing surface, reference captures and local conventions first. Preserve truth, permissions and user work first, then capabilities, readability and interaction. Simplify structure before styling and preserve distinctive product identity.

## Choose the scope

- **Explore (brand, visual direction or open-ended layout)** — show 2–3 genuinely distinct options with stable labels (A, B, C), realistic content and comparable dimensions *before* wiring into product files. Explain the trade-off and recommend one. Keep mockups separate from product code and mark illustrative vs. chosen details.
- **Preview an existing change** — use the actual rendering path, real assets and representative data. Check the closest established screen and project UI rules. Identify any placeholder elements explicitly so a preview cannot silently become a conflicting spec.
- **Refine (surgical polish)** — capture the troublesome state first. Fix the specific friction and sibling inconsistencies it exposes while preserving working layout structure, row separators and unrelated controls. Do not silently redesign working adjacent areas.
- **Design or redesign** — build hierarchy around the real job. Working tools need fast scanning, reading views need a comfortable measure, showcases must visibly demonstrate the real feature (not collapsed chrome). When the user supplies reference screenshots, name and carry over the specific concrete quality (layout rhythm, contrast, density, restraint) instead of guessing “more premium.” A visual reset still preserves user data and essential capabilities.

## Edit meaning before styling

Give every visible string a job: orientation, action, state, attribution, instruction or recovery where it affects decisions. Run a **subtraction pass** before finishing: cut duplicate titles, taglines, repeated counts, nearby paraphrases and filler promises; replace heavy bordered secondary pills with quiet borderless or icon controls where unmistakable.

- **Crisp labels & terminology:** Use direct verbs without repeating the container’s title (`Save` inside an `Edit Profile` dialog, not `Save Profile Edit`). Keep distinct destructive scopes unmistakable (`Reset appearance` vs. `Reset all data`). When renaming a concept or section, grep all user-facing strings across sibling views so old terms never linger.
- **Persistent, accessible meaning:** Keep essential meaning outside placeholders and hover. Use accessible names, consistent vocabulary and correct pluralization. Never run broad text replacements across stored values, historical quotes or identifiers.
- **Visual hierarchy, spacing & color:** Give the primary artifact space. Keep one clear primary action per view or step, visually demote secondary and destructive actions, and reserve the primary accent color for the 1–2 highest-priority actions per screen. Reuse the project’s typography and spacing tokens; on greenfield tool/app UIs, lock one font family, a tight 3–4 stop type scale (no oversized hero headings on compact tools), and one fixed spacing scale — snap off-scale numbers instead of drifting (e.g., no `18 px` inside a `4/8 px` system). Build hierarchy by stepping neutral tones down or up *before* making text larger or bolder, enforce proximity (labels visibly closer to their own control than to neighboring groups), and use concentric nested radii (`outer = inner + padding`) whenever rounded containers nest.
- **Icons, hit targets & motion:** Reuse the project’s existing icon set (never mix ad-hoc SVGs beside it; on greenfield UIs pick one cohesive non-default icon pack). Keep inline icons/arrows optically at or below adjacent text height, give interactive icon-only controls at least a `44×44 px` hit target with whitespace, keep semantic colors consistent (success/win = green, destructive/ended = red) with cues beyond color, and provide crisp `:hover`/`:focus-visible` states (watch CSS specificity clobbering `:hover`). Use subtle, fast motion only where user-triggered state changes (press, open/close, expand, tab switch) and at most one focal reveal — skip blanket scroll fade-ins and uniform card hover-lifts.
- **Honest states:** Design useful empty, loading and failure states alongside filled states. Hide empty/unavailable disclosure controls before render rather than letting them vanish on click. Keep status, scope, unsaved edits, uncertainty and conflicts visible.

## Preserve the journey

Read [surface patterns](references/surfaces.md) for lists, editors, dialogs, messages, maps, responsive/mobile adaptation and walkthroughs. Trace shared components, CSS rules and persisted state before editing — consolidate duplicated surfaces instead of adding a competing variant.

- **Control continuity & symmetry:** Toggling a mode button in place must invert to its return action (`Back`), never morph into an unrelated action (`Download`). Compact or mini controls must preserve symmetric core operations (e.g., scrub + back/forward skip).
- **Mobile adaptation:** When desktop panels or modals become full-bleed on narrow screens, strip desktop drop shadows, backdrop dimming and floating-overlay assumptions that obscure captions or collide with controls.
- **Complete the check:** Inspect actual data schemas and field constraints before finalizing components, then inspect the rendered result at reading size against realistic dirty data (overlong/non-ASCII names, missing avatars/images, zero/null/error states, real logos) across narrow mobile and desktop widths. Re-read any approved preview/spec from disk after compaction so approved elements aren’t dropped. Stop when the requested friction is resolved and essential capabilities hold.
