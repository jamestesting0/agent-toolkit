---
name: optimize
description: Diagnose or improve slow, costly or clumsy workflows, approaches, CI, tests, builds and product performance. Use for bottlenecks, lag, freezes, rework, manual friction, “is there a smarter/better way to do this?”, latency, throughput, memory or compute cost. Skip routine test runs, status checks, greenfield feature design and readability-only cleanup.
---

# Optimize the outcome

## Core invariants (non-negotiable)

- **Populated real-user workload first:** Profile end-to-end interactive user journeys on a **realistic populated dataset/save** (never empty or clean test fixtures alone). Rank user-felt stalls (`>50–100 ms`, freezes, large transfers) and fix cheap-to-iterate layers before touching sub-millisecond microbenchmarks.
- **No proxy-metric substitution:** Measure the exact stage causing the user’s symptom (e.g., actual GPU draw/frame completion or click-to-paint time, never CPU-side call submission alone).
- **Zero-gain scope audit:** If a prescribed optimization checklist yields zero gains, audit uncovered scope and solver/harness assumptions *before* running expensive final packaging or declaring the floor reached.
- **Resource and build-tree hygiene:** Reuse persistent incremental build trees and compiler caches instead of creating throwaway multi-GB cold builds per worker; throttle concurrent GPU/browser load so checks never freeze the host display or fill disk.

Start from the outcome the user or system actually wants — not the current ritual. Find out what slows it down, causes rework, wastes effort or caps its quality. Choose a measure that reflects that experience (time, manual interventions, rework or error rate, output quality or cost) and a guarantee the change must preserve. “Why is it slow?” or “is there a better way?” calls for a diagnosis. When asked to fix it, carry the best justified change through verification.

Keep the investigation proportional. A job timeline can settle a scheduling question; a noisy regression may need a controlled replay; a clunky process may need a zero-base rethink. Use the relevant guide only when it helps:

- [Workflows and approaches](references/workflows.md) — rethinking how a task, process or pipeline works for better effectiveness, quality or leverage.
- [Developer feedback](references/feedback.md) — local iteration, builds, tests and CI.
- [Product performance](references/performance.md) — requests, data access, UI, compute and memory.

## Find the constraint

Follow a representative action or run to its **end-to-end user-visible result on realistic data scale** (populated caches, real history/DB size, real concurrency — inspect local live/populated profiles when authorized instead of trusting an empty dev fixture). Separate value-creating work from waiting, manual handoffs and rework caused by upstream errors. For a regression, compare with a known good run and check what changed in the workload or environment.

Estimate the most a proposed fix could improve. If removing that cost entirely would barely move the user-visible outcome, look elsewhere. For broad requests, prioritize recurring friction or delays by impact, frequency and people affected. Keep rare but serious stalls or failure modes visible.

## Choose a solution that fits

Treat both the current approach and any suggested fix as hypotheses. Question the approach before tuning its steps: ask whether a step or requirement can disappear, whether a fundamentally simpler or higher-quality method achieves the goal directly, and whether smaller batches or an earlier discriminating check can prevent late rework. Push deterministic repetition into simple code or checks and reserve human or model judgment for genuinely ambiguous decisions — automate only after the simplified workflow is proven. Compare credible alternatives with leaving things alone, accounting for maintenance, contention, migration, failure recovery and shifted costs.

When the mechanism or method is unfamiliar or alternatives are close, study applicable documentation and working implementations. Look for the failure case and the conditions behind reported gains. Check which ideas fit local versions, scale and constraints. Resolve the deciding unknown with the cheapest informative local check. Skip a broad search when the evidence is clear.

## Verify the gain

When implementing, isolate the effect of a reversible change. Compare old and new versions on the same representative populated cases (including a realistic failure or edge case for workflow changes), keeping inputs, resources and cache conditions comparable. Repeat enough to distinguish real gains from noise. Check the full workflow and the behavior most at risk. Keep required checks, safety stops and correctness guarantees intact. Surface any proposed change to freshness, precision or quality as a separate decision.

If the improvement vanishes, yields zero gains across an initial target list, or breaks a guarantee, revise or back out only your own change and reassess uncovered constraints before packaging or adding complexity. Stop when the goal is met or further complexity has no demonstrated payoff.

Lead with the effect on the user’s goal. If a step got faster or cleaner but the overall outcome stayed the same, say so up front. Give before and after evidence in useful units (time, steps, rework, error rate, quality or cost), how they were measured, what stayed correct and any material cost or uncertainty. If representative measurement is unavailable, state what you verified, label estimates and give the smallest remaining check. Avoid expensive or disruptive experiments outside the authorized scope.
