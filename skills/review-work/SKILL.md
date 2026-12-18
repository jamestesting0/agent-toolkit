---
name: review-work
description: Assess a plan, algorithm, implementation or diff for defects or readiness. Use for “gate review”, independent review loops, “what did we miss?”, “safe to ship?” and rechecks after fixes. Skip routine self-checks and purely visual inspections.
---

# Review the promised outcome

Treat a proposed fix as a hypothesis. A request to explain a past review does not reopen the gate.
Recover the original request, explicit exclusions and latest corrections. Identify the actual
revision or plan, comparison point, included uncommitted changes and any missing context. Separate
what the user asked for from the implementer's proposed method. Review without changing the product
unless fixes are also authorized.

## Pick the right question

- **Plan** — can the proposed steps deliver the outcome? Verify key assumptions against the actual
  system. Check ordering, existing alternatives, irreversible steps, rollback and how success will
  be observed. A viable plan can pass before implementation.
- **Implementation** — inspect the actual diff and surrounding callers. Check behavior and project
  guarantees separately. Trace one normal path, its reverse or recovery path, and the failure that
  would matter most. Include shared consumers. Look for an untested path that would still give green
  checks, such as a mock accepting a write with no matching record. Check auth, permissions, trust
  boundaries and backward compatibility with existing persisted data or callers when touched. For
  architectural changes, check who owns the rule, whether old callers still work and what a likely
  next change costs.
- **Gate** — decide whether the deliverable is ready for its stated use. Check that the evidence
  covers the actual revision and user journey. Exercise the real surface where available and
  permitted. Reuse relevant rendered evidence for UI work. Code inspection cannot prove usability.

## Challenge findings

Try to disprove each potential blocker. Check caller validation, persistence constraints, cleanup,
existing behavior and the specification. Reproduce it when practical. Otherwise give the exact
reachable path. A hypothetical future feature or a preference for another design is insufficient.
A rare but credible data-loss path matters. Distinguish pre-existing defects from introduced ones.

Example: a duplicate reservation looks possible from a read followed by a write. Inspect the write
predicate and loser handling. If only one writer can succeed and the loser gets a conflict, drop the
finding. If both callers announce success, show how the unmatched write reaches that response.

## Independence and follow-through

A gate can be solo. When independent review is explicitly requested and permitted, use one
read-only reviewer. Give them the request, scope, exact revision or plan, relevant evidence and
constraints. Ask for a counterexample and a verdict without suggesting the expected answer. Include
local changes the reviewer otherwise cannot see. Verify outside findings against the integrated
result just as you would your own. A reviewer’s suggestion alone does not expand the agreed scope.
If independence is unavailable, give the solo assessment and mark required independent approval
inconclusive. Never silently replace a requested model.

When repairs are authorized, fix confirmed issues and rerun affected checks. Recheck changed
paths and open findings against the current base and requirements. Close each finding with
evidence of a fix or a reason it does not apply. Leave unrelated cleanup out of the diff.

For an explicitly requested independent review loop, default to one review and at most one
focused recheck within the available budget. Recheck only material changes and unresolved
findings. Include evidence for disputed items. Skip another round for preferences alone.
Report remaining disagreement and distinguish the reviewer’s last verdict from your own.
Exhausting the budget grants no approval.

## Return a verdict

For a gate, lead with Pass, Fail or Inconclusive. For a focused review, answer the specific question
first. Explain what the verdict means for the requested decision before listing technical evidence.
Group blockers by cause with severity, file and line or other location, trigger,
impact and evidence. For each confirmed blocker still open, recommend a concrete remedy and how to
verify it. List real non-blocking defects separately as follow-up notes rather than inflating them
into blockers, and omit pure style preferences. When evidence is insufficient, identify the smallest
check that would settle the question.
A known failure remains a failure even with other checks pending. State the scope of a pass without inventing findings.
A review-only task ends here. Continue any separately authorized follow-through. Approval alone
grants no permission to merge or deploy.
