---
name: polish-loop
description: Manual only. Run only when the user explicitly invokes polish-loop for a polish or release-readiness pass on a real product, flow or deliverable. Skip routine coding, internal codebase refactors and standalone PR reviews.
---

# Polish Loop

## Core invariants (non-negotiable)

- **Manual-only:** Run only on a direct user request to use this skill. A mention in a review, a repository instruction or another agent’s suggestion does not count. Work independently of other skills and plugins.
- **Real rendering path & native assets first:** Confirm the surface uses the product’s real rendering path, shared controls and native assets — never polish a conceptual HTML/SVG placeholder or promote mockups straight into product code.
- **Real use before harnesses; preserve what works:** Drive the real interface/flow interactively first, capture before-state evidence and protect working separators, controls and sibling breakpoints (desktop ↔ mobile) during every round.
- **Domain-completeness & perceptual micro-craft bar:** Before ending a round, ask what obvious domain information or direct action a real user expects here, and inspect zoomed pixels (alignment, icon family, semantic colors, hover/focus, anti-slop copy) instead of trusting green test counts.

**Make the real job better, then show what improved without losing what already worked.** Judge
quality for this job and these people, not by a generic checklist. The person choosing the result
and the person doing the daily work may differ; don't impress one by making life harder for the
other. This skill does not authorize deployment, publication or public contract changes.

## Start with use, not a harness

Confirm whether the request is review-only or authorized to edit, and note the current revision and
any pre-existing uncommitted changes so you preserve them. Identify the user's most important job,
the result they should reach and the capability, contract or behavior you must keep.

Drive the real interface, command or output interactively yourself first instead of writing a
synthetic harness up front. Confirm it uses the real assets, fonts, overlays and rendering path.
Use realistic inputs and an authorized environment; run state-changing or failure checks on a safe
copy. Capture the concrete **before** state (exact flow, inputs and observed result) for both the
first real friction and the protected behavior before changing anything. If there is no previous
version, start from a real example or an explicit acceptance bar. Don't invent a baseline,
preference or finding. If you cannot observe the real path or a faithful local substitute, stop and
report what blocks verification and the smallest setup or access needed rather than editing blindly.

When an alternative matters, compare the actual default or strongest practical substitute under
matching conditions and name its trade-off. Don't cherry-pick a weak rival, replace useful features
with a cleaner-looking demo or add features merely to look competitive. Absence of customer evidence
means customer preference stays a hypothesis.

## Run the next useful round

1. **Pick the concern.** Prioritize friction by what it costs the user, how often it occurs and what
   happens if you're wrong. Look at real-use details where repeated use or trust breaks down:
   missing domain essentials (scores, breakdowns, direct primary action without extra hops),
   native-asset and icon-family parity, micro-alignment (`~2 px`), hover/focus polish, anti-slop
   copy, sibling mobile/desktop parity, and the corners people hit first — empty or first-run,
   pending or slow states, messy or long inputs, rotation/resize and cancel, retry or recovery. A
   visual defect can justify a small pass; possible lost work takes precedence. Keep edits tied to
   user-visible quality; flag internal architectural debt or out-of-scope features separately rather
   than refactoring broadly mid-polish.
2. **Choose evidence that changes the decision.** Start with the smallest faithful replay. One
   screenshot may settle alignment (zoomed crops, not just full-page thumbnails), not interaction.
   For a speed claim use matching populated workloads and conditions. When existing data could be
   replaced or modified, use a disposable borderline case and inspect what actually survived. Take
   on a broader test only if it can change what you do. Avoid building a general harness before
   discovering a need.
3. **Change, replay and decide (skip in review-only).** Make the smallest in-scope, reversible
   change that fixes the underlying friction — never mask it by clipping content, silencing errors
   or faking loading states, and never delete working separators or adjacent controls while tuning
   spacing. Replay the same job and protected behavior (including sibling mobile/desktop views when
   applicable) against the rebuilt or updated artifact, waiting for the observable result rather
   than an intermediate snapshot. Add a fresh adjacent case when it could expose overfitting. A real
   failure isn't canceled out by a better average or prettier screenshot. Keep the improvement,
   revise it or roll back only that round's edits without disturbing earlier verified rounds or
   unrelated local work. If signals conflict, resolve the difference or narrow your claim.
4. **Reprioritize.** End the round with what you learned and what, if anything, is now worth doing.
   If a change keeps trading one regression for another or consecutive rounds stop removing real
   user friction, step back to the root cause or stop rather than churning. Before stopping, check
   the most consequential plausible failure at the depth the request warrants. Use an independent,
   uncoached reviewer only when delegation is explicitly authorized; otherwise note when
   discoverability deserves fresh eyes. Say when a fixture, emulation or self-review falls short of
   real users or production.

## Match effort to intent

- **Review only**: diagnose and verify through real use without editing tracked files (or writing a
  ledger unless asked). Return prioritized findings, before evidence and what still works.
- **“A bit” or “quick”**: focus on the named surface and its important neighboring behavior. Don't
  turn a tiny fix into a full audit. Flag consequential surprises separately.
- **Unspecified**: infer a reasonable starting depth from the stakes, what's wrong today, what you
  can verify and how easily a change can be undone. Adjust when you learn more.
- **“To the max” or “release-ready”**: look deeper and farther where it matters. Test awkward
  transitions, negative cases and small details that undermine confidence. Finish additional rounds
  only if the expected benefit justifies them. Protect quality by cutting optional scope before
  cutting verification.

Plan in meaningful rounds, never a quota of commands, tokens, edits or rounds. Reserve effort for
the final replay. In edit passes, if an obvious, in-scope and reversible improvement needs one more
useful pass, take it without asking. Respect explicit limits and permissions. If a hard limit blocks
an important fix or check, preserve the last verified state and report what passed, what remains and
the smallest extension or access that would help. Cheap is not permission to change public
contracts, write to live systems or publish.

## Keep the learning, not the paperwork

For repeat polish work, reuse the canonical local ledger at `.local/polish-loop/ledger.md`; for a
one-off pass, keep a short handoff in your reply instead. Link **goal → concern → check → evidence →
decision → revisit condition** only when a later pass will benefit. Include the revision, scenario
and preconditions that matter. Update or retire resolved entries in place and preserve user edits;
stale evidence can suggest what to recheck, not prove it still passes. Before writing, confirm the
file is ignored (`git check-ignore`); if not, add `.local/polish-loop/` only to the local git
exclude file from `git rev-parse --git-path info/exclude` — never modify tracked `.gitignore` for
the ledger, and skip it if local exclusion isn't possible. Clean up temporary fixtures, safe copies
and scratch created during replays, and keep raw replays, transcripts, sensitive data and scratch
out of the deliverable.

## Finish honestly

Stop when the real job and its most important plausible failure have been checked at the requested
depth, must-keep behavior holds and no worthwhile in-scope change remains. Keeping a good original
is a valid result. If a material risk remains unverified, don't call it ready. Briefly report **what
improved (with concrete before and after evidence), what still works and what you couldn't verify**.
No numeric polish scores, filler experiments or promises of customer preference.
