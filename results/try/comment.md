<!-- pairrun -->
## pairrun (quick) · ✅ 6 passed

**Quick mode: counts only, timing not measured.** Requests, errors and database queries were counted; page speed needs a full run.

<details><summary>6 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | Requests in all | 45, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 24–28 → 24–27, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshots | Requests in all | 44, unchanged (every run) | any change in every run |
| ✅ | snapshots | Queries in all | 21, unchanged (every run) | +5 queries or +20% in a step, in every run |
| ✅ | snapshot | Requests in all | 8, unchanged (every run) | any change in every run |
| ✅ | snapshot | Queries in all | 21, unchanged (every run) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>How this was measured</summary>

3 runs per side, alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, AMD EPYC 7763 64-Core Processor), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
Base: `9effab821871428e89f81d0eca00ea6493e7f5a2` at merge base `9effab8`; PR: `9effab821871428e89f81d0eca00ea6493e7f5a2` at `9effab8`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
Took 1 min 2 s · raw samples: `result.json in the pairrun-results artifact`
</details>
