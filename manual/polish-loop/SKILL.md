---
name: polish-loop
description: Manual only. Use for an explicitly requested polish or release-readiness pass. Honor review-only requests. This skill does not authorize deployment, publication, or scope changes.
---

# Polish Loop

**Make the real job better, then show what improved without losing what already worked.** Judge quality for this job and these people, not by a generic checklist. The person choosing the result and the person doing the daily work may differ; don't impress one by making life harder for the other.

## Start with use, not a harness

Identify the user's most important job and the result they should reach. Follow the normal path in the current version yourself, without a click script. Use realistic inputs and an authorized environment; run writeful or failure checks on a safe copy. Find the first friction that would actually affect the user's choice. If there is no previous version, start from a real example or an explicit acceptance bar. Don't invent a baseline, preference, or finding.

Name the capability, contract, or behavior you must keep. When an alternative matters, compare the actual default or strongest practical substitute under matching conditions and name its trade-off. Don't cherry-pick a weak rival, replace useful features with a cleaner-looking demo, or add features merely to look competitive. Absence of customer evidence means customer preference stays a hypothesis.

## Run the next useful round

1. **Pick the concern.** Prioritize friction by what it costs the user, how often it occurs, and what happens if you're wrong. Look at small details where they affect repeated use or trust: clarity, alignment, focus, feedback, handoffs, or recovery. A visual defect can justify a small pass; possible lost work takes precedence.
2. **Choose evidence that changes the decision.** Start with the smallest faithful replay. One screenshot may settle alignment, not interaction. For a speed claim use matching workloads and conditions. When existing data could be replaced or modified, use a disposable borderline case and inspect what actually survived. Take on a broader test only if it can change what you do. Avoid building a general harness before discovering a need.
3. **Change, replay, and decide.** Make the smallest in-scope change that addresses the cause, then repeat the same job and check the important protected behavior. Wait for the observable result, not a snapshot partway through. Add a fresh adjacent case when it could expose overfitting. A real failure isn't canceled out by a better average or prettier screenshot. Keep the improvement, revise it, or leave the original in place. If signals conflict, resolve the difference or narrow your claim.
4. **Reprioritize.** End the round with what you learned and what, if anything, is now worth doing. Before stopping, check the most consequential plausible failure at the depth the request warrants. Use an uncoached reviewer if discoverability deserves a second view. Say when a fixture, emulation, or self-review falls short of real users or production.

## Match effort to intent

- **“A bit” or “quick”**: focus on the named surface and its important neighboring behavior. Don't turn a tiny fix into a full audit. Flag consequential surprises separately.
- **Unspecified**: infer a reasonable starting depth from the stakes, what's wrong today, what you can verify, and how easily a change can be undone. Adjust when you learn more.
- **“To the max” or “release-ready”**: look deeper and farther where it matters. Test awkward transitions, negative cases, and small details that undermine confidence. Finish additional rounds only if the expected benefit justifies them. Protect quality by cutting optional scope before cutting verification.

Plan in meaningful rounds, never a quota of commands, tokens, edits, or rounds. Reserve effort for the final replay. If an obvious, in-scope and reversible improvement needs one more useful pass, take it without asking. Respect explicit limits and permissions. If a hard limit blocks an important fix or check, preserve the last verified state and report what passed, what remains, and the smallest extension or access that would help. Cheap is not permission to change public contracts, write to live systems, or publish.

## Keep the learning, not the paperwork

For repeat work, reuse a relevant ignored local ledger such as `.local/polish-loop/ledger.md`, or keep a short handoff for a one-off. Link **goal → concern → check → evidence → decision → revisit condition** only when a later pass will benefit. Include the revision, scenario, and preconditions that matter. Update existing entries and preserve user edits; stale evidence can suggest what to recheck, not prove it still passes. Verify the file is ignored before writing; if it isn't and you can't safely arrange local exclusion, skip it. Keep raw replays, transcripts, sensitive data, and scratch out of the deliverable. No external service, database, or prerequisite skill needed.

## Finish honestly

Stop when the real job and its most important plausible failure have been checked at the requested depth, must-keep behavior holds, and no worthwhile in-scope change remains. Keeping a good original is a valid result. If a material risk remains unverified, don't call it ready. Briefly report **what improved, what still works, and what you couldn't verify**. No numeric polish scores, filler experiments, or promises of customer preference.
