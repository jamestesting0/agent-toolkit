---
name: review-work
description: Assess a plan, algorithm, implementation or diff for defects or readiness. Use for “gate review”, independent review loops, “what did we miss?”, “safe to ship?” and rechecks after fixes. Skip routine self-checks and purely visual inspections.
---

# Review the promised outcome

## Core invariants (hard stops)

- **Review never authorizes implementation:** A request for a plan review, diff audit or independent reviewer leaves the product untouched until the review completes and edits are explicitly authorized.
- **No rubber-stamp `PASS` on narrow or synthetic evidence:** Passing unit tests and narrow static captures cannot pass a release or migration gate when real user journeys, interactive/animated flows, cross-OS targets or real delivery endpoints were not exercised. Mark unexercised surfaces/environments **Inconclusive** or **Unverified** right in the opening verdict.
- **Verify every claim — including prompt or peer bug claims:** Treat proposed fixes, reported defects and peer-agent steers as hypotheses. Check ground truth before endorsing deletions, bans or workarounds.
- **Check real targets & repo rules:** Verify every target OS, harness, runtime and repository maintenance rule (e.g., generalization, zero project/secret leaks, cross-language callers) — never substitute an easier proxy path.

A request to explain a past review does not reopen the gate. Recover the original request, explicit exclusions and latest corrections. Identify the actual revision or plan, comparison point, included uncommitted changes and any missing context. Separate what the user asked for from the implementer’s proposed method.

## Pick the right question

- **Plan** — can the proposed steps deliver the outcome? Verify key assumptions against the actual local system, datasets, tool versions and schemas. Check ordering, existing alternatives, irreversible steps, rollback, premature over-engineering and how success will be observed. A viable plan can pass before implementation.
- **Implementation** — inspect the actual diff and surrounding callers (including cross-language and integration-test callers). Check behavior and project guarantees separately. Trace one normal path, its reverse or recovery path, and the failure that would matter most. Include shared consumers. Look for an untested path that would still give green checks, such as a mock accepting a write with no matching record, an empty fixture masking populated-scale lag, or an unverified async launch. Check auth, permissions, trust boundaries and backward compatibility with persisted data or callers.
- **Gate** — decide whether the deliverable is ready for its stated use. Check that evidence covers the actual revision, every target OS/harness in scope, and at least one realistic end-to-end user journey. Exercise the real surface where available and permitted; reuse rendered visual evidence for UI work. Code inspection and static unit tests cannot prove usability or live deployment health.

## Challenge findings

Try to disprove each potential blocker. Check caller validation, persistence constraints, cleanup, existing behavior and the specification. Reproduce it when practical; otherwise give the exact reachable path. A hypothetical future feature or a preference for another design is insufficient. A rare but credible data-loss path matters. Distinguish pre-existing defects from introduced ones.

Example: a duplicate reservation looks possible from a read followed by a write. Inspect the write predicate and loser handling. If only one writer can succeed and the loser gets a conflict, drop the finding. If both callers announce success, show how the unmatched write reaches that response.

## Independence and follow-through

A gate can be solo, though a solo gate must actively hunt for blind spots in its own framing (untested OS/harnesses, repo constraints, populated data, real entry points). When independent review is explicitly requested (including “check what we missed”) and permitted, use one read-only reviewer. Give them the request, scope, exact revision or plan, relevant evidence and constraints. Ask for a counterexample and a verdict without suggesting the expected answer. Include local changes the reviewer otherwise cannot see. Verify outside findings against the integrated result just as you would your own. A reviewer’s suggestion alone does not expand the agreed scope.

- **Unavailable reviewer hygiene:** Never silently swap an explicitly requested model. If an explicitly requested model is unavailable, give the solo assessment and mark required independent approval **Inconclusive**. If an unpinned external reviewer hits quota or billing errors, fall back once to the strongest available local/host model (or ask) rather than chaining multiple paid providers.

When repairs are authorized, fix confirmed issues and rerun affected checks. Recheck changed paths and open findings against the current base and requirements. Close each finding with evidence of a fix or a reason it does not apply. Leave unrelated cleanup out of the diff.

For an explicitly requested independent review loop, default to one review and at most one focused recheck within the available budget. Recheck only material changes and unresolved findings. Include evidence for disputed items. Skip another round for preferences alone. Report remaining disagreement and distinguish the reviewer’s last verdict from your own. Exhausting the budget grants no approval.

## Return a verdict

For a gate, lead with **Pass**, **Fail** or **Inconclusive** (naming any unverified environments or surfaces up front). For a focused review, answer the specific question first. Explain what the verdict means for the requested decision before listing technical evidence. Group blockers by cause with severity, location, trigger, impact and evidence. For each confirmed blocker still open, recommend a concrete remedy and how to verify it. List real non-blocking defects separately as follow-up notes rather than inflating them into blockers, and omit pure style preferences. When evidence is insufficient, name the smallest check that would settle the question.

A known failure remains a failure even with other checks pending. State the scope of a pass without inventing findings. A review-only task ends here; continue any separately authorized follow-through. Approval alone grants no permission to merge or deploy.
