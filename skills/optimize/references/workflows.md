# Redesign workflows and approaches

Use this guide when an existing process, method or pipeline feels clunky, error-prone, overly
manual or low-leverage — not merely slow.

## Separate the goal from the ritual

Start from the real decision, artifact or outcome the workflow exists to produce. Trace a recent
representative run end to end, including one that failed, stalled or needed rework.

- **Value vs. failure demand:** separate steps that directly produce the outcome from work caused
  by earlier mistakes (retries, clarifications, flaky reruns, manual cleanup, handoff mismatches).
- **Decision value:** for every review, check, report or approval step, ask what decision its output
  can actually change. A step whose output never changes action is pure drag.
- **Zero-base question:** if we were solving this goal from scratch today with current tools, would
  this approach or step exist at all?

## Rethink in order

Avoid optimizing or automating a broken process. Work down this sequence before tuning individual
steps:

1. **Delete** — remove steps, handoffs, redundant approvals and unused outputs that do not protect
   a real risk or improve the outcome.
2. **Replace or simplify the method** — check whether a fundamentally better mechanism solves the
   root goal directly (for example, an API instead of scraping, deterministic rendering instead of
   flaky browser automation, smaller batches instead of risky mega-runs, or an earlier cheap
   discriminator before expensive compute or human review). Look outside the project when strong
   external precedents could change the choice.
3. **Mistake-proof upstream** — eliminate recurring rework at its source through clearer inputs,
   tighter contracts or automated pre-checks rather than adding more downstream inspection.
4. **Split determinism from judgment** — move repeatable, mechanical steps into one simple script,
   template or check; reserve human or model judgment strictly for ambiguous decisions. Prefer a
   deterministic script or single step over a multi-step agent loop whenever predictability suffices.
5. **Automate last** — automate only after the simplified workflow is proven on real cases, and
   weigh ongoing maintenance against the effort saved.

## Prove the smarter way wins

Never declare a new workflow better on intuition alone. Compare the old and new approaches on the
same representative cases — including an edge or failure case that must still stop or fail loudly:

- Measure the criteria that fit the goal: output quality, failure or rework rate, manual
  interventions, elapsed time, resource cost and maintenance overhead.
- Account for migration cost and failure recovery if the new approach breaks.
- Keep safety boundaries and required human approvals intact; never trade away correctness or
  visibility just to remove friction.
