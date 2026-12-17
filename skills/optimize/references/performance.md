# Follow the product workload

Choose inputs that reproduce the complaint, including realistic size and concurrency. Pair the
target metric with a check that would catch a misleading win. Use the relevant rows only.

| Symptom | Distinguishing observation | Check alongside the gain |
| --- | --- | --- |
| Slow command or request | Separate queue time, external calls, computation and delivery. Compare typical and slow successful requests. | Errors, timeouts, freshness and time to the actual result. |
| More data makes it slower | Compare operation count, rows examined, bytes transferred and repeated work as input grows. | Ordering, permissions, pagination, updates and write cost. |
| Sluggish interaction | Trace input through processing, layout and display. Check cold start and repeat use separately. | Responsiveness during work, focus, scroll position and stale displays. |
| Low training or inference throughput | Separate input stalls, transfers, compilation and compute. Time completed work on the target hardware. | Peak memory, output quality, numerical agreement and latency. |
| Memory or compute cost | Compare peak and retained memory or cost per successful unit at equal load. | Extra I/O, retries, longer waits or lower capacity elsewhere. |

## Test the mechanism

If each leaderboard row causes a remote lookup, count calls as the list grows. A bounded batch
may remove most round trips without a persistent cache. Check missing records, ranking ties
and visibility rules. If a single slow query dominates instead, inspect its plan before changing
the caller.

A faster kernel may leave training unchanged when the loader starves the device. Measure a
representative step after warm-up and account for asynchronous completion. Hold shape, hardware,
precision and effective workload fixed for a direct comparison. If any changes, describe the
trade-off separately. Compare against a trusted result, including gradients when training.

Use samples large enough for the statistic you report. Show spread when runs vary. Check error
rates alongside latency so fast failures cannot masquerade as improvement. Remove temporary
instrumentation and confirm the result still holds under normal conditions.
