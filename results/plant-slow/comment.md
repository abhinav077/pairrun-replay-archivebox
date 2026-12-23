<!-- pairrun -->
## pairrun · ⛔ 2 regressions · ⚠️ 4 warnings · ❔ 2 inconclusive · ✅ 16 passed

| | Flow · step | Metric | Base | PR | Change | Verdict |
|---|---|---|---|---|---|---|
| ⛔ | home | LCP | 198 ms | 306 ms | +55% (+108 ms) (+42% … +66%) | Regression |
| ⛔ | snapshots | LCP | 184 ms | 300 ms | +65% (+120 ms) (+55% … +76%) | Regression |
| ⚠️ | home | FCP | 198 ms | 306 ms | +55% (+108 ms) (+42% … +66%) | Slower |
| ⚠️ | home | TTFB | 62 ms | 179 ms | +185% (+115 ms) (+162% … +193%) | Slower |
| ⚠️ | snapshots | FCP | 184 ms | 300 ms | +65% (+120 ms) (+55% … +76%) | Slower |
| ⚠️ | snapshots | TTFB | 57 ms | 172 ms | +205% (+116 ms) (+192% … +214%) | Slower |
| ❔ | home | Server CPU | 105 ms | 110 ms | +4% (+5 ms) (−5% … +10%) | Inconclusive |
| ❔ | snapshots | Server CPU | 100 ms | 100 ms | +6% (+6 ms) (±0% … +13%) | Inconclusive |

📍 **home** · LCP +55% (+108 ms) (+42% … +66%), FCP, TTFB → `archivebox/core/admin_snapshots.py:1057` *(in your diff)*, near line 1055
📍 **snapshots** · LCP +65% (+120 ms) (+55% … +76%), FCP, TTFB → `archivebox/core/admin_snapshots.py:1057` *(in your diff)*, near line 1055

🖼️ **home:** LCP element `h1#site-name > a > span.branding-label` (the same on base)

🖼️ **snapshots:** LCP element `h1#site-name > a > span.branding-label` (the same on base)

🐢 **home** · slower on the server: `GET /admin/core/snapshot/` (`SnapshotAdmin.changelist_view`, `archivebox/core/admin_snapshots.py:1055`) 29 ms → 146 ms

🐢 **snapshots** · slower on the server: `GET /admin/core/snapshot/` (`SnapshotAdmin.changelist_view`, `archivebox/core/admin_snapshots.py:1055`) 30 ms → 146 ms

ℹ️ Memory growth in "home" wasn't checked: loop 2 loaded a whole new page (a page.goto to another address, a reload, or a link the app doesn't handle itself), which frees the memory being measured.

<details><summary>16 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | home | Main-thread CPU | −2% (−10 ms) (−5% … ±0%) | 5.0% |
| ✅ | home | Requests in all | 45, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 24–38 → 24–34, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshots | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | snapshots | Main-thread CPU | −1% (−4 ms) (−2% … +1%) | 5.0% |
| ✅ | snapshots | Requests in all | 44, unchanged (every run) | any change in every run |
| ✅ | snapshots | Queries in all | 21 → 21–31, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshot | LCP | −2% (−2 ms) (−7% … +4%) | 7.6% |
| ✅ | snapshot | CLS | ±0.000 (±0.000 … ±0.000) | 0.027 |
| ✅ | snapshot | FCP | −2% (−2 ms) (−7% … +4%) | 10.0% |
| ✅ | snapshot | TTFB | +1% (±0 ms) (−3% … +5%) | 10.0% |
| ✅ | snapshot | Main-thread CPU | −2% (−1 ms) (−3% … ±0%) | 5.0% |
| ✅ | snapshot | Server CPU | ±0% (±0 ms) (−11% … +11%) | 13.7% |
| ✅ | snapshot | Requests in all | 8, unchanged (every run) | any change in every run |
| ✅ | snapshot | Queries in all | 21, unchanged (every run) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>Screenshots of the slower flows</summary>

In the results folder, next to result.json:

- home · open: base `diagnostics/home-base-126.step-1.png`, PR `diagnostics/home-pr-127.step-1.png`
- snapshots · open: base `diagnostics/snapshots-base-130.step-1.png`, PR `diagnostics/snapshots-pr-131.step-1.png`
</details>

<details><summary>How this was measured</summary>

20 pairs (checked at 20: every blocking metric decided), alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, AMD EPYC 9V74 80-Core Processor), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
All flows ran: there's no flow coverage for this merge base yet (the warm workflow on the default branch records it).
Base: `9effab821871428e89f81d0eca00ea6493e7f5a2` at merge base `9effab8`; PR: `be50b1ef6fe4904916f68817d7f0bb1a6e30173e` at `be50b1e`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Paired Wilcoxon + Hodges-Lehmann with a bootstrap interval; Holm-corrected for LCP and CLS, Benjamini-Hochberg for the rest.
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
The diagnostic runs also recorded CPU profiles (a sample every 250 µs, browser and Node server). A function counts as slower when both PR runs spent more time in it than both base runs, by at least 5 ms and 20%; it explains a CPU result but never decides one. Those runs record coverage too, which keeps V8 from optimizing, so a function's times there are larger than in the timed runs: compare base's with the PR's.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
A query is slower when its time per execution is at least 50% longer over the pairs (the interval's lower end) and costs at least 2 ms more per run; that warns, and blocks when Postgres's plan for it has a new full scan.
Took 3 min 55 s · raw samples: `result.json in the pairrun-results artifact`
</details>
