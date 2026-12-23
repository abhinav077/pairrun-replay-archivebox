<!-- pairrun -->
## pairrun · ⛔ 2 regressions · ⚠️ 5 warnings · ❔ 2 inconclusive · ✅ 17 passed

| | Flow · step | Metric | Base | PR | Change | Verdict |
|---|---|---|---|---|---|---|
| ⛔ | home · open | Database | 0× | 80× · 45 ms | `select "core_tag"."id", "core_tag"."created_by_id", "core_tag"."created_at", "core_tag"."modified_at", "core_tag"."na … e "core_snapshot_tags"."snapshot_id" = ?` · during `GET /admin/core/snapshot/` | N+1 queries (SQLite) |
| ⛔ | snapshots · open | Database | 0× | 80× · 47 ms | `select "core_tag"."id", "core_tag"."created_by_id", "core_tag"."created_at", "core_tag"."modified_at", "core_tag"."na … e "core_snapshot_tags"."snapshot_id" = ?` · during `GET /admin/core/snapshot/` | N+1 queries (SQLite) |
| ⚠️ | home | TTFB | 80 ms | 100 ms | +25% (+20 ms) (+23% … +27%) | Slower |
| ⚠️ | home | Server CPU | 125 ms | 160 ms | +32% (+40 ms) (+27% … +37%) | Slower |
| ⚠️ | snapshots | FCP | 204 ms | 228 ms | +10% (+21 ms) (+6% … +13%) | Slower |
| ⚠️ | snapshots | TTFB | 72 ms | 92 ms | +29% (+21 ms) (+25% … +32%) | Slower |
| ⚠️ | snapshots | Server CPU | 120 ms | 160 ms | +35% (+42 ms) (+31% … +41%) | Slower |
| ❔ | home | LCP | 216 ms | 230 ms | +7% (+14 ms) (+4% … +9%) | Inconclusive |
| ❔ | snapshots | LCP | 204 ms | 228 ms | +10% (+21 ms) (+6% … +13%) | Inconclusive |

📍 **home · open** · N+1 queries (SQLite) `select "core_tag"."id", "core_tag"."created_by_id", "core_tag"."created_at", "core_tag"."modified_at", "core_tag"."name" from "core_tag" inner join "core_snaps…` → `archivebox/core/admin_snapshots.py:1058` *(called from your diff)*
📍 **snapshots · open** · N+1 queries (SQLite) `select "core_tag"."id", "core_tag"."created_by_id", "core_tag"."created_at", "core_tag"."modified_at", "core_tag"."name" from "core_tag" inner join "core_snaps…` → `archivebox/core/admin_snapshots.py:1058` *(called from your diff)*
📍 **home** · TTFB +25% (+20 ms) (+23% … +27%), Server CPU → `archivebox/core/admin_snapshots.py:1057` *(in your diff)*, near line 1055
📍 **snapshots** · FCP +10% (+21 ms) (+6% … +13%), TTFB, Server CPU → `archivebox/core/admin_snapshots.py:1057` *(in your diff)*, near line 1055

🐢 **home** · slower on the server: `GET /admin/core/snapshot/` (`SnapshotAdmin.changelist_view`, `archivebox/core/admin_snapshots.py:1055`) 38 ms → 57 ms

🐢 **snapshots** · slower on the server: `GET /admin/core/snapshot/` (`SnapshotAdmin.changelist_view`, `archivebox/core/admin_snapshots.py:1055`) 38 ms → 58 ms

🔗 **home · open:** TTFB +20 ms; this step's database queries took 38 ms longer (80 more queries).

🔗 **snapshots · open:** FCP +21 ms; this step's database queries took 38 ms longer (80 more queries).

ℹ️ Memory growth in "home" wasn't checked: loop 2 loaded a whole new page (a page.goto to another address, a reload, or a link the app doesn't handle itself), which frees the memory being measured.

<details><summary>17 passed · smallest change this run could catch</summary>

| | Flow · step | Metric | Change | Could catch |
|---|---|---|---|---|
| ✅ | home | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | home | FCP | +7% (+14 ms) (+4% … +9%) | 10.0% |
| ✅ | home | Main-thread CPU | −1% (−4 ms) (−2% … +1%) | 5.0% |
| ✅ | home | Requests in all | 45, unchanged (every run) | any change in every run |
| ✅ | home | Queries in all | 24–38 → 106–116, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshots | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | snapshots | Main-thread CPU | −1% (−4 ms) (−3% … +1%) | 5.0% |
| ✅ | snapshots | Requests in all | 44, unchanged (every run) | any change in every run |
| ✅ | snapshots | Queries in all | 21 → 103–113, varies between runs | +5 queries or +20% in a step, in every run |
| ✅ | snapshot | LCP | −3% (−4 ms) (−6% … +1%) | 5.6% |
| ✅ | snapshot | CLS | ±0.000 (±0.000 … ±0.000) | 0.020 |
| ✅ | snapshot | FCP | −3% (−4 ms) (−6% … +1%) | 10.0% |
| ✅ | snapshot | TTFB | +3% (+1 ms) (−4% … +10%) | 14.3% |
| ✅ | snapshot | Main-thread CPU | ±0% (±0 ms) (−2% … +2%) | 5.0% |
| ✅ | snapshot | Server CPU | ±0% (±0 ms) (±0% … +1%) | 10.0% |
| ✅ | snapshot | Requests in all | 8, unchanged (every run) | any change in every run |
| ✅ | snapshot | Queries in all | 21, unchanged (every run) | +5 queries or +20% in a step, in every run |
</details>

<details><summary>Screenshots of the slower flows</summary>

In the results folder, next to result.json:

- home · open: base `diagnostics/home-base-126.step-1.png`, PR `diagnostics/home-pr-127.step-1.png`
- snapshots · open: base `diagnostics/snapshots-base-130.step-1.png`, PR `diagnostics/snapshots-pr-131.step-1.png`
</details>

<details><summary>How this was measured</summary>

20 pairs (checked at 20: a blocking regression found, so more pairs could only add detail), alternating (base, PR, PR, base…) on one machine (GitHub-hosted, 4 vCPUs, INTEL(R) XEON(R) PLATINUM 8573C), one warm-up per side thrown away, fresh browser context every run. Browser: chromium 161.0.8219.4.
All flows ran: there's no flow coverage for this merge base yet (the warm workflow on the default branch records it).
Base: `9effab821871428e89f81d0eca00ea6493e7f5a2` at merge base `9effab8`; PR: `13e1231900a428ac45edd44e66d476a4b2aaa0d6` at `13e1231`. Started with plain commands; the side not being measured was paused.
Server spans: SQLite queries from OpenTelemetry (the app's own OpenTelemetry).
Paired Wilcoxon + Hodges-Lehmann with a bootstrap interval; Holm-corrected for LCP and CLS, Benjamini-Hochberg for the rest.
Requests and errors are exact counts per flow step (each step waits until the network is quiet). A finding is reported only if it shows in every PR run and in no base run; a new error, in at least half of the PR runs and no base run.
The diagnostic runs also recorded CPU profiles (a sample every 250 µs, browser and Node server). A function counts as slower when both PR runs spent more time in it than both base runs, by at least 5 ms and 20%; it explains a CPU result but never decides one. Those runs record coverage too, which keeps V8 from optimizing, so a function's times there are larger than in the timed runs: compare base's with the PR's.
Database queries are counted per flow step from the server spans above (and from Postgres's statement log for a Postgres database); a query's shape is its text with the values stripped. The time after a count (`24× · 14 ms`) is how long those queries kept the page waiting: each query's own time plus the wait until the next one, up to 10 ms.
A query is slower when its time per execution is at least 50% longer over the pairs (the interval's lower end) and costs at least 2 ms more per run; that warns, and blocks when Postgres's plan for it has a new full scan.
Took 3 min 56 s · raw samples: `result.json in the pairrun-results artifact`
</details>
