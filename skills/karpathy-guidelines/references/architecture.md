# Choosing boundaries that survive change

Use the questions that could change the design. A new module, interface or service should make a
specific change safer or easier. The smallest useful design may require moving an existing rule.

## Find the owner

Trace one request from entry point to visible result, then interrupt it at the most expensive failure.
Identify who decides, who commits state, who can retry and who reports the result. Include alternate
entry points such as scheduled jobs, imports and administrative actions. Look for a rule enforced only
by a UI, or a cache treated as an authority. Keep permissions explicit across each boundary.

Choose the place that can actually guarantee the invariant. A process-local lock cannot arbitrate
independent workers. A durable write cannot guarantee a downstream notification arrived. Decide how
to identify the operation and distinguish a retry from a new request.

For long-running work, distinguish a past observation from a decision that still holds. A stored
“waiting for approval” flag may outlive the request. Reconcile it with the current request and
revision before prompting again. Missing evidence of approval never grants permission. Verify
both the closed case and a genuinely pending one.

## Compare the shapes that could work

- Keep the change local when only one caller owns the behavior and its failure handling.
- Share a decision when separate entry points must agree. Let callers retain different presentation,
  authorization or scheduling policies. Similar syntax alone gives little reason to couple them.
- Isolate an external dependency when its protocol, latency or failure model leaks into domain logic.
  Keep the boundary in the language of the caller. Avoid a mirror of the vendor API.
- Introduce a job, queue or separate service only for a demonstrated reliability, scaling or ownership
  need. Account for retries, ordering, observability, deployment and the burden of local development.

If an unfamiliar mechanism could change the choice, check primary documentation or study a
working implementation before deciding. Verify that its assumptions and failure handling fit
this project. Skip a broad search when local constraints already settle the question.

Try one likely next change taken from a requirement, existing variant or recurring request. Which
modules and tests change? Can an old caller silently bypass the new rule? If a predicted extension
has no evidence, defer the extension point. Use the opportunity to simplify an awkward boundary when
doing so reduces total complexity within scope.

## Preserve guarantees across time

For persisted or public contracts, inspect existing records, readers, writers and deployed versions.
Choose an order in which every intermediate state works. If old readers cannot handle new writes,
upgrade readers first or use a deliberate maintenance window. Decide how to resume a partial migration,
verify results and recover after new-format data exists. Reverting code alone may lose access to it.
Remove temporary compatibility paths when the last consumer is demonstrably gone.

Trace duplicated events, cancellation, stale callbacks, deletion and restart where reachable. Make
completion observable. A failed attempt must not undo a newer success. Bound scans and resource
lifetimes against the actual workload. Measure before accepting extra caches or background work.

## Worked decision

A scheduled action and a button both reserve a slot. Sharing the button handler would bind the job
to interactive permissions. Let each entry point establish its authority and call one reservation
operation that atomically claims the slot. Keep delivery separate. If publication fails, retain the
claim and surface the delivery gap. Verify concurrent attempts, retry and a stale cancellation against
the real persistence boundary. A purely cosmetic button change needs none of this machinery.

For a consequential choice, give the recommendation, decisive constraint, main cost, rejected
alternative and condition for reconsideration. Use existing decision records when in scope.
