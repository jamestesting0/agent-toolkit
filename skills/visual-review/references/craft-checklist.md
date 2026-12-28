# Perceptual micro-craft checklist

Use zoomed component crops and computed geometry checks (bounding boxes, centerlines, font sizes)
alongside full-page captures. Full-page thumbnails hide alignment, asset and contrast bugs.

## 1. Geometry, alignment and spacing

- **Centerlines and baselines:** Paired icons, chevrons, play buttons and text labels align within
  `~2 px` across 1-digit to max-digit values (check SVG `viewBox` padding and asymmetric CSS grids,
  not just box boundaries).
- **Unified spacing:** Sibling tabs, rows, buttons and section gaps share consistent heights and
  symmetric margins; row separators survive surgical polish.
- **Zero collisions:** No overlapping controls, text clipping, floating-launcher collisions
  (e.g., floating action buttons over corner controls), off-screen connectors or overflow at
  `320–390 px`.
- **Minimum legibility:** Labels, captions and chart/graph text remain comfortably readable at
  delivery size on mobile without pinch-zooming.

## 2. Native-system and asset parity

- **Single visual language:** New or edited controls match adjacent native controls in font family,
  weight/outline, gradient direction, border weight, scrim opacity, press feedback and sound/motion.
- **Coherent icon family:** Never mix colored/emoji icons beside flat monochrome icons, use
  pixelated/stretched sprites or ship flipped/upside-down artwork.
- **Semantic color & contrast:** Success/win uses green, destructive/error/ended uses red, and
  captions/overlays stay clearly readable against both light and dark surfaces (no desktop drop
  shadows hazing mobile captions).

## 3. Interactive polish and anti-slop

- **Hover and focus:** Every clickable control shows a clean, intentional `:hover` and
  `:focus-visible` state; no ugly pill artifacts or CSS specificity overrides killing hover.
- **No scaffolding slop:** Zero meta/demo disclaimers (“Preview only”, “Try demo”, “Sample”),
  redundant container nouns (`Finish Setup` inside a `Setup` card), native `title` tooltip spam on
  obvious buttons or raw internal/localhost URL hover previews.
- **State continuity:** Toggling a mode button flips it cleanly to its return action (`Back`) in the
  same slot; zero-item menus/outlines stay hidden before render; keyboard shortcuts still work right
  after pointer clicks.

## 4. Viewer comprehension and sibling completeness

- **Real feature visible:** Each screen (especially on mobile) visibly demonstrates the real task
  or content rather than collapsed drawers, stacked headers or empty chrome.
- **Domain completeness:** Obvious domain details a real user expects (scores, breakdowns, status,
  direct primary action without needless hops) are present and accurate.
- **Sibling parity:** Check every entry point, tab and breakpoint (`mobile` ↔ `desktop`, every tab
  in a multi-tab dialog, every view/mode sharing a HUD or toolbar) before declaring a pass.
