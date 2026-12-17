---
name: optimize
description: Diagnose or improve slow CI, tests, builds, developer workflows and product performance. Use for bottlenecks, performance regressions, latency, throughput, memory or compute cost. Skip routine test runs, status checks and readability-only cleanup.
---

# Optimize the outcome

Find out who waits, what they are waiting for and how often. Choose a measure that reflects
their experience and a guarantee the change must preserve. “Why is it slow?” calls for a
diagnosis. When asked to fix it, carry the best justified change through verification.

Keep the investigation proportional. A job timeline can settle a scheduling question.
A noisy performance regression may need a controlled replay. Use the relevant guide only
when it helps.

- [Developer feedback](references/feedback.md) — local iteration, builds, tests and CI.
- [Product performance](references/performance.md) — requests, data access, UI, compute and memory.

## Find the constraint

Follow a representative action to its useful result. Start with available timings, traces,
profiles or operation counts. Separate time spent waiting from time doing work. For a regression,
compare with a known good run and check what changed in the workload or environment.

Estimate the most a proposed fix could save. If removing that cost entirely would barely move
the outcome, look elsewhere. For broad requests, prioritize recurring delays by time saved,
frequency and people affected. Keep rare but serious stalls visible.

## Choose a solution that fits

Treat the suggested fix as a hypothesis. Consider whether work can disappear, be reused safely,
start earlier or cost less. Compare credible alternatives with leaving things alone. Account for
maintenance, contention, failure recovery and costs shifted to another person or system.

When the mechanism is unfamiliar or alternatives are close, study applicable documentation and
working implementations. Look for the failure case and the conditions behind reported gains.
Check which ideas fit the local versions, scale and constraints. Resolve the deciding
unknown with the cheapest informative local check. Skip a broad search when the evidence is clear.

## Verify the gain

When implementing, isolate the effect of a reversible change. Compare the same case before and
after, keeping inputs, resources and cache conditions comparable. Repeat enough to distinguish
the effect from normal variation. Check the full workflow and the behavior most at risk. Keep
required checks and correctness guarantees intact. Surface any proposed change to freshness,
precision or quality as a separate decision.

If the improvement vanishes or a guarantee breaks, revise or back out only your own change.
Reassess the bottleneck before adding another optimization. Stop when the goal is met or further
complexity has no demonstrated payoff.

Lead with the effect on the user’s goal. If a step got faster but the overall wait stayed the same,
say so up front. Give before and after values in useful units, how they were measured, what
stayed correct and any material cost or uncertainty. If representative measurement is unavailable, state what you
verified, label estimates and give the smallest remaining check. Avoid expensive or disruptive
experiments outside the authorized scope.
