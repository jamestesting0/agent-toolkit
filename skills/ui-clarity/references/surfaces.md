# Surface patterns

## Collections and records

Search opens the matching object. Keep sort, filters, position and selection when returning. If a
selection drops out of scope, update details and actions together. Empty results must not leave
an old record actionable. Make clearing filters obvious. Preserve exact historical version links
and distinguish a proposal from acceptance or execution. Keep row separators, density and column
alignment consistent across sibling lists.

## Editors, dialogs and interactive controls

Separate saved input, generated suggestions, accepted versions and dirty edits. Never overwrite
one form while saving another. Keep a person's explanation separate from a later interpretation.
Preserve input after validation, network and permission failures. Let keyboard users dismiss dialogs
and return focus to the opener. Avoid passive updates that steal focus. Make reset scope explicit.

- **Spatial button-slot continuity:** A control that toggles a view or mode (`Read along`, `Expand`,
  `Filter`) must invert in place to its clear return action (`Back`, `Collapse`) rather than
  morphing into an unrelated action (`Download`, `Share`) in the same slot.
- **Symmetric compact controls:** Mini players, compact toolbars and mobile strips must keep core
  paired controls balanced (for example, both `-15s` and `+15s`, plus draggable scrub where space
  allows) instead of dropping one half arbitrarily.
- **Hover, tooltips and focus traps:** Provide crisp `:hover` and `:focus-visible` states on every
  clickable control (verify CSS specificity doesn’t flatten them). Avoid native `title` tooltips on
  self-evident buttons and raw internal/localhost URL status previews on in-app navigation controls.
  After pointer clicks on controls like fullscreen toggles, ensure keyboard shortcuts (`Space`,
  arrow keys) still perform the expected media/app action instead of re-triggering the focused button.
- **Empty controls:** If a toggleable outline, menu or section has no items, omit or disable it
  before render rather than showing a live button that disappears when clicked.

## Responsive and mobile adaptation

Desktop chrome rarely translates verbatim to phones. When a surface becomes full-bleed or stacked
on narrow screens:

- Strip desktop modal drop shadows, heavy backdrop dimming and sidebars that bleed over mobile
  captions, controls or primary media.
- Preserve safe spacing around floating launchers, system bars and on-screen keyboards so primary
  buttons never overlap floating controls or hide typed input.
- Mirror structural alignment and spacing fixes back to sibling desktop views (and vice versa) so
  one breakpoint doesn’t drift while the other is polished.

## Messages and asynchronous actions

Update the existing display when that fully communicates a selection change. Avoid duplicate
confirmations. Keep unfinished operations visibly pending. If storage succeeds and notification
fails, distinguish those outcomes and offer a delivery retry when supported. Preserve the previous
valid result after a failed replacement. Check who can see and operate each control. Keep internal
resource/system lifecycle notes out of user-facing status embeds unless they affect user action.

## Maps, graphs, diagrams and workflows

Give spatial information a usable canvas. Show a legible initial neighborhood or true overview
(clustered/spatial rather than an endless vertical list) with clear layered drill-down and return.
Keep the camera stable on selection and theme changes. Preserve scope, selection and view on Back.
Avoid empty drilldowns, off-screen connectors, unreadably tiny labels, hijacked page scroll and
pointer-only exploration. Clarify inferred versus observed connections and provide a readable
alternative when the visual alone is insufficient.

## Walkthroughs and examples

Show the actual feature and result in the main story on **both** desktop and mobile (never waste
mobile beats opening collapsed menus or circling icons). Keep the same example, revision and state
across views. Use verified host references and distinguish illustrations from real outcomes. Make
progression reversible with smooth transitions and a reduced-motion alternative. Keep live edits
separate from scripted states. Pause captions during exploration and resume without destroying
changes. Label examples and preserve originals when making copies.
