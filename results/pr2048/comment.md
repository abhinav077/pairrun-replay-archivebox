<!-- pairrun -->
## pairrun · ✅ 24 passed

ℹ️ Memory growth in "home" wasn't checked: loop 2 loaded a whole new page (a page.goto to another address, a reload, or a link the app doesn't handle itself), which frees the memory being measured.

<details><summary>24 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | LCP | +1% (+2 ms) (−2% … +4%) | 5.3% |
| ✅ | home | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | home | FCP | +1% (+2 ms) (−2% … +4%) | 10.0% |
| ✅ | home | TTFB | ±0% (±0 ms) (−1% … +2%) | 10.0% |
| ✅ | home | Main-thread CPU | ±0% (±0 ms) (−1% … +1%) | 5.0% |
| ✅ | home | Server CPU | ±0% (±0 ms) (±0% … +4%) | 10.0% |
| ✅ | home | Requests in all | 44, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 20–27 → 20–27, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshots | LCP | −1% (−2 ms) (−5% … +3%) | 6.0% |
| ✅ | snapshots | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | snapshots | FCP | −1% (−2 ms) (−5% … +3%) | 10.0% |
| ✅ | snapshots | TTFB | +1% (+1 ms) (−1% … +3%) | 10.0% |
| ✅ | snapshots | Main-thread CPU | ±0% (+1 ms) (−1% … +1%) | 5.0% |
| ✅ | snapshots | Server CPU | ±0% (±0 ms) (−3% … +4%) | 10.0% |
| ✅ | snapshots | Requests in all | 43, unchanged (every run) | any change in every run |
| ✅ | snapshots | Queries in all | 17–20 → 17–20, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshot | LCP | +1% (+2 ms) (−1% … +5%) | 5.0% |
| ✅ | snapshot | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | snapshot | FCP | +1% (+2 ms) (−1% … +5%) | 10.0% |
| ✅ | snapshot | TTFB | +4% (+1 ms) (±0% … +7%) | 10.0% |
| ✅ | snapshot | Main-thread CPU | −1% (−1 ms) (−2% … +1%) | 5.0% |
| ✅ | snapshot | Server CPU | −3% (−1 ms) (−13% … ±0%) | 12.9% |
| ✅ | snapshot | Requests in all | 8, unchanged (every run) | any change in every run |
| ✅ | snapshot | Queries in all | 19, unchanged (every run) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>How this was measured</summary>

40 pairs (checked at 20, 30 and 40: still unclear at 20 and 30), alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, AMD EPYC 7763 64-Core Processor), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
All flows ran: there's no flow coverage for this merge base yet (the warm workflow on the default branch records it).
Base: `2d8aeed3b80689a1f2ac564a2d26b6c22652315f` at merge base `2d8aeed`; PR: `e598bd072fbd8f3b0427aacf930f63403ab8e561` at `e598bd0`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Paired Wilcoxon + Hodges-Lehmann with a bootstrap interval; Holm-corrected for LCP and CLS, Benjamini-Hochberg for the rest.
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
The diagnostic runs also recorded CPU profiles (a sample every 250 µs, browser and Node server). A function counts as slower when both PR runs spent more time in it than both base runs, by at least 5 ms and 20%; it explains a CPU result but never decides one. Those runs record coverage too, which keeps V8 from optimizing, so a function's times there are larger than in the timed runs: compare base's with the PR's.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
A query is slower when its time per execution is at least 50% longer over the pairs (the interval's lower end) and costs at least 2 ms more per run; that warns, and blocks when Postgres's plan for it has a new full scan.
Took 6 min 54 s · raw samples: `result.json in the pairrun-results artifact`
</details>
