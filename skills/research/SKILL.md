---
name: research
description: Build deep technical understanding from primary sources, papers, specs and polished implementations. Use before designing difficult algorithms or unfamiliar systems, when studying proven works for inspiration, comparing approaches or tools, investigating upstream behavior, or answering technical questions that depend on outside evidence. Skip explanations based solely on already supplied material.
---

# Research for real understanding

## Core invariants (non-negotiable)

- **Check local ground truth first:** Before drafting plans or searching outside, inspect actual local workspaces, prepared datasets, installed tool versions, supported harnesses and supplied references (binaries, assets, repos) so designs never rest on stale assumptions.
- **Verify supposed limitations empirically:** Never take an older doc, config or status quo at face value when a fast local probe can test whether the current version actually supports the capability.
- **Go deep on hard problems before settling:** Study primary sources, papers, specs and polished implementations thoroughly before compromising on a shallow fallback or inventing speculative layers.
- **Keep findings compact and in the requested medium:** Synthesize the mental model, mechanism and decision concisely; put large multi-section specs in a file rather than dumping walls into chat, skip unsolicited report files for routine research and never post externally.

Build an accurate, usable technical understanding from primary evidence instead of guessing from memory, echoing summaries or inventing a naive first draft when strong prior work exists. Match depth to the stakes: a direct lookup for a narrow fact, a targeted check for a tool or upstream bug, or a thorough cross-approach study before designing a difficult algorithm, system or product. Research alone ends with clear technical understanding and actionable findings; when implementation is also requested, carry what you learned directly into the design and checks.

## Frame the problem and scope

Identify what you need to understand and what question, decision or build it serves:

- **Existing system:** read the local implementation, prepared datasets, constraints, versions, past decisions and what must keep working before searching outside. For a slowdown or defect, locate the real path first.
- **New or hard problem:** pin down the goal, operating constraints, evaluation bar and the hardest subproblems that determine whether the result actually works.
- **Concept, spec or factual question:** skip local boilerplate and go straight to authoritative primary sources.

Treat any proposed solution, local doc claim or early intuition as a hypothesis to test, not a conclusion to confirm. State which unknown would change the answer or design. Keep private code, internal names, credentials and logs out of public searches.

## Map the options before zooming in

For a narrow factual or version-specific question, go straight to the authoritative source. For an unfamiliar domain, algorithm or design problem, map the **materially different families of approaches** before committing to one library, paper or pattern (for example, distinct algorithmic paradigms, architectures or product models), covering both battle-tested foundations and credible recent work.

Choose references by craft, maturity and fit to the actual constraints, not popularity alone. A smaller, well-engineered implementation under matching constraints often teaches more than a famous repository. Prefer primary artifacts (source code, papers, specs, RFCs, official docs, changelogs and upstream issues) over derivative blog posts, summaries or forks repeating the same claim.

## Study how strong works actually succeed

Read past abstracts, READMEs and headline claims to understand the real mechanism and what separates a polished work from a toy version:

- **Production code and libraries:** trace a real path from entry point to the decisive operation. Inspect tests, defaults, edge cases and failure recovery, plus design notes, PRs or issues that explain why a trade-off was chosen. Distinguish observed behavior from inferred author intent.
- **Papers and algorithms:** identify the core mechanism, assumptions, strongest baseline, evaluation conditions and known failure modes. Compare equations against reference code when available, and check whether claimed gains survive equal compute budgets, data splits, scale and hardware.
- **Specs, protocols and versioned tools:** verify behavior against documentation and live probes for the exact target version. Note invariants, limits, deprecations, migration traps, maintenance health, license terms, integration cost and exit path.
- **Interfaces and workflows:** examine real journeys, edge states and recovery paths rather than static screenshots, and separate transferable interaction principles from context-specific style.

Extract the non-obvious craft behind strong results: data and state representations, invariants, evaluation harnesses, sensible defaults, failure safeguards and the mistakes mature works already learned to avoid. Borrow ideas and principles without assuming permission to copy code or assets.

## Stress-test and synthesize

Actively try to change your own mind. Look for counterexamples, regressions, rejected designs, upstream bugs and workloads where the leading approach loses. Ask what a maintainer will have to debug a year from now. Reconcile conflicting evidence by scope, version and strength, and keep genuine unresolved disagreements visible.

Compare strong candidates on the same real case. When combining ideas beats picking a single winner, synthesize the compatible mechanisms across references into a coherent technical model or design direction. For each idea worth carrying forward, name the problem it solves, how it works, what it assumes and whether to **adopt**, **adapt** (and how) or **leave behind** (and why).

If a deciding unknown remains, resolve it with the smallest authorized, isolated local check; otherwise name the check and outcome that would reverse the recommendation. Never treat published benchmarks as local measurements or launch heavy jobs on the strength of a research request.

## Deliver usable understanding

Lead with the mental model, finding or recommended direction and its main trade-offs. Tie important claims to exact primary sources at stable versions or revisions when possible, and separate observed facts, inferences and remaining uncertainty. If access was partial, state what you actually read.

A link list or surface summary leaves the job unfinished: explain how the core mechanisms work, why polished works make those choices and what concretely changes in how we should understand or build the target. Stop when further reading is unlikely to change the understanding or decision, or when the agreed budget is reached. Keep the result in the requested format, with no unsolicited report files, external posts or unasked delegation.
