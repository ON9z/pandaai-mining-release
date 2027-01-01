# PandaAI Factor Research Report

- Candidates: 5; completed: 5; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0019
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Raw CLI payloads (including `raw_result` paths) were excluded from this release; see `docs/DATA_AVAILABILITY.md`.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| size | 0 | -0.0526 | -0.2233 | 30.57% | 5.81% | 1.76% | 28.81% | 1.2488 | 22.59% | 71.43% |
| vq_bm_gross | 1 | 0.0470 | 0.2846 | 11.90% | 3.81% | 1.15% | 10.75% | 0.6223 | 18.79% | 60.71% |
| v_comp | 1 | 0.0598 | 0.2143 | 8.42% | 3.80% | 1.15% | 7.27% | 0.4432 | 13.43% | 50.00% |
| v_bm_ttm | 1 | 0.0643 | 0.1692 | 7.65% | 3.65% | 1.10% | 6.55% | 0.4223 | 12.71% | 50.00% |
| v_ev_ebit_lyr | 0 | -0.0318 | -0.1976 | 5.67% | 2.14% | 0.65% | 5.02% | 0.2771 | 26.01% | 53.57% |
