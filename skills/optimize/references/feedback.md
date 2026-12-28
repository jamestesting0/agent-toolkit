# Shorten the feedback loop

Identify the next decision a developer needs to make. A focused local failure, a preview ready
to inspect and permission to merge are different milestones. Track the relevant ones separately.

## Read a real run

Pick a frequent change and follow it from edit or push through queueing, setup, work and result.
Include reruns and manual handoffs. Compare incremental runs with incremental runs and clean runs
with clean runs. The longest dependent chain determines completion. Concurrent jobs overlap.

Example: setup takes 20 seconds, then unit and integration tests run concurrently for 40 and
90 seconds. The gate takes 110 seconds. Halving unit time saves 20 seconds of runner use and
can expose a unit failure sooner. It saves zero seconds on a green gate. Moving a required
check earlier helps only if its inputs are ready and runner capacity allows it.

## Match the intervention to the delay

- **Waiting for a useful failure.** Run the smallest discriminating check first. Surface frequent,
  actionable failures early. Keep independent checks moving while useful work remains. Avoid
  launching a duplicate job when the right revision is already being checked. Prefer completion
  notifications to repeated status checks. Before waiting, identify the decision the result blocks.
- **Repeated setup & cold builds.** Find the step repeated per test, worker or job. Narrow expensive
  fixtures to consumers. Reuse persistent incremental build directories, fast build generators and
  compiler caches (`ccache`/`sccache`, incremental toolchains) across runs and parallel lanes
  instead of spinning up throwaway multi-GB cold build trees per worker. Verify cache invalidation
  on source, dependency, toolchain and environment changes that affect results.
- **Too much work per edit.** Trace actual dependencies and match check weight to the changed layer
  (don’t rebuild giant simulations for unrelated UI/script edits). Before changing selection rules,
  verify representative edits to docs, source, shared configuration, generated inputs and renamed
  files. Include indirect consumers. Fall back to broader coverage when impact is unknown. Confirm
  required checks still report for each relevant event.
- **A slow tail & host contention.** Inspect per-test setup, execution and teardown. Balance shards
  by observed duration. Check isolation, database capacity, disk headroom, GPU contention and queue
  delays before increasing concurrency — throttling parallel heavy browser/GPU jobs prevents host
  hangs and noisy timings. Compare total compute as well as elapsed time.
- **Reruns.** Separate flaky tests, infrastructure failures and deterministic defects. Fix the
  cause. Preserve failure visibility and test isolation. A retry that hides a race can increase
  both runtime and risk.

When people repeatedly intervene, trace a recent stalled task. Separate decisions that require
human authority from routine failures the system can resolve on its own. Before adding another
review or checkpoint, identify the specific failure it would catch and the wait it adds. Compare
time to completion and manual interventions on similar tasks, including one that must still stop.

For a pipeline change, verify a representative failure still blocks completion as intended.
Use an isolated fixture or existing evidence where possible. Local timings cannot establish
hosted queue time. Report the scope of the result.
