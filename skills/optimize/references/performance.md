# Follow the product workload

Choose inputs that reproduce the complaint at **realistic populated scale and concurrency** (check
actual populated local databases, histories or saves when available — empty test profiles routinely
hide O(N²) scans, deserialization stalls and oversized transfers). Pair the target metric with a
check that would catch a misleading win, and never substitute a proxy metric from an earlier stage
for the user-visible completion time. Use the relevant rows only.

| Symptom | Distinguishing observation | Check alongside the gain |
| --- | --- | --- |
| Slow command or request | Separate queue time, external calls, computation and delivery. Compare typical and slow successful requests. | Errors, timeouts, freshness and time to the actual result. |
| More data makes it slower | Compare operation count, rows examined, bytes transferred and repeated work on a **populated** dataset as input grows. | Ordering, permissions, pagination, updates and write cost. |
| Sluggish interaction or frame stall | Trace input through processing, layout, GPU/draw fence completion and display on populated state. Check cold start and repeat use separately; never substitute CPU call time for GPU/paint completion. | Responsiveness during work, focus, scroll position and stale displays. |
| Low training or inference throughput | Separate input stalls, transfers, compilation and compute. Time completed work on the target hardware. | Peak memory, output quality, numerical agreement and latency. |
| Memory or compute cost | Compare peak and retained memory or cost per successful unit at equal load. | Extra I/O, retries, longer waits or lower capacity elsewhere. |

## Test the mechanism

If each leaderboard row causes a remote lookup, count calls as the list grows. A bounded batch
may remove most round trips without a persistent cache. Check missing records, ranking ties
and visibility rules. If a single slow query dominates instead, inspect its plan before changing
the caller.

A faster kernel or C++ helper may leave real usage unchanged when a higher layer, loader or
network payload dominates. Measure a representative end-to-end step after warm-up and account for
asynchronous completion (GPU fences, paint frames, disk flush). Hold shape, hardware, precision
and effective workload fixed for a direct comparison. If any changes, describe the trade-off
separately. Compare against a trusted result, including gradients when training.

Use samples large enough for the statistic you report. Show spread when runs vary. Check error
rates alongside latency so fast failures cannot masquerade as improvement. Remove temporary
instrumentation and confirm the result still holds under normal conditions.
