# Perceptual micro-craft checklist

Use zoomed component crops and computed geometry checks (bounding boxes, centerlines, font sizes)
alongside full-page captures. Full-page thumbnails hide alignment, asset and contrast bugs.

## 1. Geometry, alignment and spacing

- **Centerlines and baselines:** Paired icons, chevrons, play buttons and text labels align within
  `~2 px` across 1-digit to max-digit values (check SVG `viewBox` padding and asymmetric CSS grids,
  not just box boundaries).
- **Unified spacing & proximity:** Snap margins and padding to the project’s fixed spacing scale
  (no rogue off-scale drift like `18 px` inside a `4/8 px` scale); labels sit visibly closer to
  their own control than to neighboring groups; sibling tabs, rows and buttons share consistent
  heights and symmetric margins; row separators survive surgical polish.
- **Concentric nested radii & hit targets:** Nested rounded containers follow `outer = inner + padding`
  (never identical inner/outer radii causing pinched corners). Interactive icon-only buttons provide
  at least a `44×44 px` hit area with clear surrounding whitespace.
- **Zero collisions:** No overlapping controls, text clipping, floating-launcher collisions
  (e.g., floating action buttons over corner controls), off-screen connectors or overflow at
  `320–390 px`.
- **Minimum legibility:** Labels, captions and chart/graph text remain comfortably readable at
  delivery size on mobile without pinch-zooming.

## 2. Native-system and asset parity

- **Single visual language:** New or edited controls match adjacent native controls in font family,
  weight/outline, gradient direction, border weight, scrim opacity, press feedback and sound/motion.
- **Coherent icon family & optical scale:** Never mix colored/emoji icons or ad-hoc inline SVGs
  beside a cohesive icon set, use pixelated/stretched sprites or ship flipped/upside-down artwork.
  Inline icons and arrows stay optically at or below adjacent text height unless deliberate.
- **Semantic color, accent scarcity & contrast:** Reserve primary accent color for 1–2 key actions
  per screen and step neutral tones for hierarchy before enlarging or bolding text. Success/win uses
  green, destructive/error/ended uses red, and captions/overlays stay clearly readable against both
  light and dark surfaces (no desktop drop shadows hazing mobile captions).

## 3. Interactive polish and anti-slop

- **Hover and focus:** Every clickable control shows a clean, intentional `:hover` and
  `:focus-visible` state; no ugly pill artifacts or CSS specificity overrides killing hover.
- **No scaffolding or ornament slop:** Zero meta/demo disclaimers (“Preview only”, “Try demo”,
  “Sample”), redundant container nouns (`Finish Setup` inside a `Setup` card), native `title`
  tooltip spam on obvious buttons, raw internal/localhost URL hover previews, or unrequested
  decorative gradients, glowing text, pulsing status dots, ubiquitous eyebrow tags, trailing `→`
  text arrows, blanket scroll fade-ins or uniform card hover-lifts.
- **State continuity:** Toggling a mode button flips it cleanly to its return action (`Back`) in the
  same slot; zero-item menus/outlines stay hidden before render; keyboard shortcuts still work right
  after pointer clicks.

## 4. Viewer comprehension and sibling completeness

- **Real feature visible:** Each screen (especially on mobile) visibly demonstrates the real task
  or content rather than collapsed drawers, stacked headers or empty chrome.
- **Domain completeness:** Obvious domain details a real user expects (scores, breakdowns, status,
  direct primary action without needless hops) are present and accurate.
- **Dirty-data resilience:** Verify layouts hold up under overlong/non-ASCII names, missing
  avatars/images, zero counts, null cells and error fields — not only tidy mock records.
- **Sibling parity:** Check every entry point, tab and breakpoint (`mobile` ↔ `desktop`, every tab
  in a multi-tab dialog, every view/mode sharing a HUD or toolbar) before declaring a pass.
