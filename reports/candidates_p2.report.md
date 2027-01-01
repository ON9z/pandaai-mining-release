# PandaAI Factor Research Report

- Candidates: 5; completed: 5; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0019
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Raw CLI payloads (including `raw_result` paths) were excluded from this release; see `docs/DATA_AVAILABILITY.md`.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| size | 0 | -0.0342 | -0.0591 | 20.23% | 6.31% | 1.91% | 18.32% | 0.8401 | 51.28% | 71.88% |
| v_ev_ebit_lyr | 0 | -0.0144 | 0.0982 | 3.50% | 2.91% | 0.88% | 2.62% | 0.5106 | 36.94% | 71.88% |
| v_bm_ttm | 1 | 0.0481 | 0.0742 | 1.36% | 4.65% | 1.41% | -0.05% | 0.7415 | 15.75% | 71.88% |
| v_comp | 1 | 0.0474 | 0.0929 | 0.21% | 4.44% | 1.34% | -1.13% | 0.6773 | 18.79% | 71.88% |
| vq_bm_gross | 1 | 0.0304 | 0.0681 | -0.07% | 4.41% | 1.33% | -1.40% | 0.5735 | 23.85% | 65.63% |
