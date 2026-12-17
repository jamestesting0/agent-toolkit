---
name: research
description: Investigate primary sources, papers or professional implementations for new evidence. Use for “how do other projects solve this?”, “take inspiration”, or technical decisions that hinge on outside evidence. Skip explanations based on supplied material alone.
---

# Research before choosing

For a factual question, go straight to the relevant sources. Answer with evidence, its limits and
any unresolved disagreement. Skip the project baseline and design comparison.

For a design decision, identify the uncertainty that could change the choice. Research alone ends
with findings. If implementation is requested, carry the findings into the plan and checks.

## Establish the baseline

Read the existing implementation, relevant constraints, previous decisions and versions. Identify
what already works, the simplest credible change and what must survive. For a slowdown, locate
the expensive path first. State which unknown could reverse the choice. Treat a suggested solution
as a candidate. Keep private code, names and logs out of public searches.

## Learn the mechanism

Use a focused lookup for a narrow uncertainty. For an unfamiliar design, investigate strong,
materially different approaches before committing. Select by workload, maturity and relevance.
Popularity helps discovery. A smaller implementation with the same constraints may teach more.

- For engineering precedents, follow an actual call from entry point to the decisive operation.
  Read its tests and a failure path. Look at design notes, issues or changes that explain the
  trade-off. Distinguish observed behavior from inferred author intent. Link the relevant source
  at a stable revision when possible.
- For paper-driven work, identify the contribution, assumptions, strongest baseline, evaluation
  conditions and limitations. Compare the equations to the implementation. Check whether a claimed
  improvement survives the same compute budget, data split, sequence length and hardware.
- For interfaces, inspect the journey and recovery states that solve the same user problem.
  Separate observed interactions from what a static image merely suggests.
- Check version-sensitive facts against primary documentation and the installed version. For a new
  dependency consider maintenance, license, integration cost and exit path. Borrow ideas without
  assuming permission to copy code or assets.

For each idea worth keeping, explain the problem it solves, how it works, what it assumes and what
we would adopt, adapt or leave behind. Avoid counting forks or summaries as independent evidence.

## Try to change your mind

Compare candidates on the same real case. Look for regressions, rejected designs or benchmarks
where the favorite loses. Ask what a maintainer would have to debug a year from now. If a deciding
question remains, use the smallest authorized, isolated check that can answer it. Otherwise describe
the check and the result that would change the recommendation. Never treat published throughput as
a local measurement or launch expensive jobs on the strength of a research request.

For example, before adopting per-head segmentation, check whether the reference kernel assumes
shared boundaries. Compare extra indexing and memory traffic with the current shared scheme.
A quality gain measured at a different budget leaves the throughput decision open.

## Hand off a decision

Lead with the finding or recommendation and its main cost when applicable.
Connect important claims to the exact sources or measurements. Say which ideas changed the
plan and which failed local constraints. Separate observed
facts, inferences and remaining uncertainty. If access was partial, describe what was actually read.
A source list alone leaves the engineering decision unfinished.

Stop when further reading is unlikely to change the choice or the agreed budget is reached.
If evidence is insufficient, give the safest reversible next step and what would settle the question.
Keep the result in the requested format. No automatic report files, external posts or delegation.
