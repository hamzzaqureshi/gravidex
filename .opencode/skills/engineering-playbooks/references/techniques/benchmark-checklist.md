> Source: `cursor/plugins@6e5454d` (`pstack/skills/benchmark-checklist/SKILL.md`, MIT)

# Benchmark Checklist

Use this checklist whenever you produce a performance number: a PR before-and-after, a regression claim, a hillclimb harness, or a library or config choice. Answer each question with evidence from a run, not a guess about the code.

For a quick ballpark, one run is enough. Still check questions 4 and 7, and state that it is one run. A choice between options is never a ballpark.

## Before You Run Anything

- Write down the claim you expect to make in the words you would ship (for example: "export is 30% faster at p50 on the 60k-row dataset"). The questions below test that exact sentence.
- Read the measurement script. Note what it times, counts, and ignores.
- Check host load with `uptime` and core count with `nproc`. If the machine is busy, find out what is running. If you cannot stop it, interleave both sides so both see the same noise, and state that in the report.

## The Seven Questions

1. **Why not double?** Name the limiter. Profile in a separate run you do not report, because profilers and tracers slow the work down. Inspect CPU per process (`top`, `pidstat`), a runtime profiler (`node --cpu-prof`, `py-spy`, `perf`), I/O wait, and syscall counts (`strace -c` on Linux), then map the hot spot to source. Watch the load generator too: if it saturates first, you measured the load generator. If a change did not move the number, the limiter explains why.
2. **Was it tuned?** Run every side the way production runs it: release builds, production flags and environment, batching and transaction settings, connection pools, caches as warm or cold as production sees them, and matching versions and data. If one side runs on defaults, you compared configurations, not implementations. Tune the limiter before picking a winner. If you cannot tune it, do not pick a winner from that run.
3. **Did it break limits?** Do the arithmetic. Compare bytes per second with disk and network bandwidth, operations per second times cost per operation with core count, and time saved with the time the changed piece took. Removing a piece that takes 10% of the run can make the run at most about 11% faster. A result past a physical limit measured something other than the work, such as a cache hit, a no-op, or a bug.
4. **Did it error?** Count failures and non-success responses, and verify that outputs are correct, not just present. Rejections are often fast, and timeouts and retries are slow. If the script does not count errors, add an error count.
5. **Does it reproduce?** Run each side at least 5 times, alternating (`A, B, A, B, ...`) so warmup, lazy initialization, caches, and drift favor neither. Report the median and range. A gap smaller than run-to-run variation is no measurable difference. When the call is close, use a rank-sum test or the harness's own statistics.
6. **Does it matter?** Next to any micro result, measure the end-to-end path a user waits on, with realistic data sizes and concurrency, and report the micro result as a share of the whole. A helper that takes 1% of a request can make the request at most 1% faster, however fast the helper gets.
7. **Did it even happen?** Confirm the work ran inside the timed region: the request reached the server, rows were written, bytes were read, and the code used the result. Lazy code (generators nobody iterates, promises nobody awaits, results a JIT can discard) and timeouts produce numbers for work that never happened.

## Report Format

- Lead with the verdict: `faster`, `slower`, `no measurable difference`, or `inconclusive`.
- Give the number with its unit, run count, range, and limiter. For example: "p50 41 ms to 33 ms, median of 7 runs per side, range 32 to 35 ms after, bound by JSON parsing on one core."
- Call the verdict `inconclusive` when you claim a difference but cannot name the limiter, when a side ran untuned, or when you could not check questions 4 and 7. Name the gap.
- Keep a PR body to one primary number. Put raw runs, range, and limiter evidence in a linked artifact or notes file.

## Related Playbooks

- Vet the baseline and every post-fix number in [perf-issue.md](../playbooks/perf-issue.md).
- Vet the measurement harness before freezing it in [hillclimb.md](../playbooks/hillclimb.md).
