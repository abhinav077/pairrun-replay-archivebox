<!-- pairrun -->
## pairrun · ❔ 2 inconclusive · ✅ 22 passed

| | Flow · step | Metric | Base | PR | Change | Verdict |
|---|---|---|---|---|---|---|
| ❔ | home | TTFB | 72 ms | 71 ms | −1% (−1 ms) (−3% … +12%) | Inconclusive |
| ❔ | snapshot | Server CPU | 45 ms | 50 ms | ±0% (±0 ms) (−11% … +24%) | Inconclusive |

ℹ️ Memory growth in "home" wasn't checked: loop 2 loaded a whole new page (a page.goto to another address, a reload, or a link the app doesn't handle itself), which frees the memory being measured.

<details><summary>22 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | LCP | +3% (+6 ms) (−4% … +8%) | 10.0% |
| ✅ | home | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | home | FCP | +3% (+6 ms) (−4% … +8%) | 10.0% |
| ✅ | home | Main-thread CPU | ±0% (−2 ms) (−2% … +1%) | 5.0% |
| ✅ | home | Server CPU | ±0% (±0 ms) (−4% … +4%) | 10.0% |
| ✅ | home | Requests in all | 44, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 20–28 → 20–24, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshots | LCP | ±0% (±0 ms) (−6% … +4%) | 7.9% |
| ✅ | snapshots | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | snapshots | FCP | ±0% (±0 ms) (−6% … +4%) | 10.0% |
| ✅ | snapshots | TTFB | +1% (+1 ms) (−2% … +3%) | 10.0% |
| ✅ | snapshots | Main-thread CPU | ±0% (±0 ms) (−2% … +2%) | 5.0% |
| ✅ | snapshots | Server CPU | ±0% (±0 ms) (−7% … +4%) | 10.0% |
| ✅ | snapshots | Requests in all | 43, unchanged (every run) | any change in every run |
| ✅ | snapshots | Queries in all | 17–20 → 17–21, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshot | LCP | +2% (+2 ms) (−3% … +6%) | 7.9% |
| ✅ | snapshot | CLS | ±0.000 (±0.000 … ±0.000) | 0.027 |
| ✅ | snapshot | FCP | +2% (+2 ms) (−3% … +6%) | 10.0% |
| ✅ | snapshot | TTFB | ±0% (±0 ms) (−7% … +6%) | 11.4% |
| ✅ | snapshot | Main-thread CPU | −1% (−1 ms) (−3% … +2%) | 5.0% |
| ✅ | snapshot | Requests in all | 8, unchanged (every run) | any change in every run |
| ✅ | snapshot | Queries in all | 19, unchanged (every run) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>How this was measured</summary>

20 pairs (checked at 20: every blocking metric decided), alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, Intel(R) Xeon(R) Platinum 8370C CPU @ 2.80GHz), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
All flows ran: there's no flow coverage for this merge base yet (the warm workflow on the default branch records it).
Base: `1b3fe2adb52ada4b031090bd7487cdd6f329a206` at merge base `1b3fe2a`; PR: `7a76562dda1eb55fe536a33159c1cb071cd8bd87` at `7a76562`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Paired Wilcoxon + Hodges-Lehmann with a bootstrap interval; Holm-corrected for LCP and CLS, Benjamini-Hochberg for the rest.
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
The diagnostic runs also recorded CPU profiles (a sample every 250 µs, browser and Node server). A function counts as slower when both PR runs spent more time in it than both base runs, by at least 5 ms and 20%; it explains a CPU result but never decides one. Those runs record coverage too, which keeps V8 from optimizing, so a function's times there are larger than in the timed runs: compare base's with the PR's.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
A query is slower when its time per execution is at least 50% longer over the pairs (the interval's lower end) and costs at least 2 ms more per run; that warns, and blocks when Postgres's plan for it has a new full scan.
Took 3 min 53 s · raw samples: `result.json in the pairrun-results artifact`
</details>
