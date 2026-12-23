<!-- pairrun -->
## pairrun · ✅ 24 passed

ℹ️ 1 pair left out: the CPU speed check just before it was more than 20% off this run's usual speed, so the machine was busy with something else.

ℹ️ TTFB in "snapshots" fell with run order on base only (τ −0.52), not on PR: likely base's own behaviour, such as something that grows with each run.

ℹ️ Memory growth in "home" wasn't checked: loop 2 loaded a whole new page (a page.goto to another address, a reload, or a link the app doesn't handle itself), which frees the memory being measured.

<details><summary>24 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | LCP | −6% (−10 ms) (−15% … +2%) | 15.5% |
| ✅ | home | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | home | FCP | −6% (−10 ms) (−15% … +2%) | 15.5% |
| ✅ | home | TTFB | ±0% (±0 ms) (−12% … +3%) | 10.0% |
| ✅ | home | Main-thread CPU | +1% (+3 ms) (−1% … +3%) | 5.0% |
| ✅ | home | Server CPU | ±0% (±0 ms) (−9% … +6%) | 10.0% |
| ✅ | home | Requests in all | 45, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 24–34 → 24–30, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshots | LCP | −2% (−3 ms) (−16% … +11%) | 19.3% |
| ✅ | snapshots | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | snapshots | FCP | −2% (−3 ms) (−16% … +11%) | 19.3% |
| ✅ | snapshots | TTFB | ±0% (±0 ms) (−3% … +4%) | 10.0% |
| ✅ | snapshots | Main-thread CPU | −1% (−5 ms) (−4% … ±0%) | 5.0% |
| ✅ | snapshots | Server CPU | ±0% (±0 ms) (−6% … +7%) | 10.2% |
| ✅ | snapshots | Requests in all | 44, unchanged (every run) | any change in every run |
| ✅ | snapshots | Queries in all | 21–25 → 21–27, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshot | LCP | ±0% (±0 ms) (−4% … +3%) | 6.3% |
| ✅ | snapshot | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | snapshot | FCP | ±0% (±0 ms) (−4% … +3%) | 10.0% |
| ✅ | snapshot | TTFB | +1% (±0 ms) (−4% … +8%) | 10.0% |
| ✅ | snapshot | Main-thread CPU | −1% (−1 ms) (−4% … +1%) | 6.5% |
| ✅ | snapshot | Server CPU | ±0% (±0 ms) (−13% … +22%) | 24.2% |
| ✅ | snapshot | Requests in all | 8, unchanged (every run) | any change in every run |
| ✅ | snapshot | Queries in all | 21, unchanged (every run) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>How this was measured</summary>

20 pairs (checked at 20: every blocking metric decided), alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, AMD EPYC 9V45 96-Core Processor), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
All flows ran: there's no flow coverage for this merge base yet (the warm workflow on the default branch records it).
Base: `e331e6a500894d31c4008e90104034f402a7ef1e` at merge base `e331e6a`; PR: `d881af3cc239189a89a590e6be0944ab5d0f1a67` at `d881af3`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Paired Wilcoxon + Hodges-Lehmann with a bootstrap interval; Holm-corrected for LCP and CLS, Benjamini-Hochberg for the rest.
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
The diagnostic runs also recorded CPU profiles (a sample every 250 µs, browser and Node server). A function counts as slower when both PR runs spent more time in it than both base runs, by at least 5 ms and 20%; it explains a CPU result but never decides one. Those runs record coverage too, which keeps V8 from optimizing, so a function's times there are larger than in the timed runs: compare base's with the PR's.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
A query is slower when its time per execution is at least 50% longer over the pairs (the interval's lower end) and costs at least 2 ms more per run; that warns, and blocks when Postgres's plan for it has a new full scan.
Took 3 min 34 s · raw samples: `result.json in the pairrun-results artifact`
</details>
