# PandaAI Factor Research Report

- Candidates: 12; completed: 12; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0019
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Raw CLI payloads (including `raw_result` paths) were excluded from this release; see `docs/DATA_AVAILABILITY.md`.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| size | 0 | -0.0441 | -0.1316 | 25.35% | 6.06% | 1.83% | 23.52% | 0.9629 | 53.88% | 73.33% |
| vq_bm_gross | 1 | 0.0381 | 0.1654 | 5.47% | 4.11% | 1.24% | 4.23% | 0.6050 | 28.79% | 63.33% |
| v_ev_ebit_lyr | 0 | -0.0226 | -0.0787 | 4.54% | 2.54% | 0.77% | 3.77% | 0.4416 | 45.01% | 63.33% |
| v_bm_ttm | 1 | 0.0559 | 0.1203 | 4.20% | 4.18% | 1.26% | 2.94% | 0.6372 | 22.17% | 61.67% |
| v_comp | 1 | 0.0534 | 0.1496 | 4.05% | 4.13% | 1.25% | 2.80% | 0.6114 | 24.25% | 63.33% |
| v_bm_lf | 1 | 0.0566 | 0.1204 | 3.73% | 4.12% | 1.25% | 2.48% | 0.6124 | 22.03% | 61.67% |
| v_sp_ttm | 1 | 0.0368 | 0.0553 | 1.31% | 2.94% | 0.89% | 0.42% | 0.5023 | 26.09% | 63.33% |
| v_sp_lyr | 1 | 0.0377 | 0.0584 | 1.28% | 2.90% | 0.88% | 0.40% | 0.4907 | 26.75% | 63.33% |
| v_ps_ttm | 0 | -0.0367 | -0.0473 | 1.25% | 2.95% | 0.89% | 0.36% | 0.5002 | 26.07% | 63.33% |
| vq_bm_roa | 1 | 0.0414 | 0.0799 | 1.41% | 5.10% | 1.54% | -0.13% | 0.5421 | 20.09% | 65.00% |
| vq_bm_roe | 1 | 0.0418 | 0.0708 | -0.41% | 4.27% | 1.29% | -1.70% | 0.5101 | 16.66% | 58.33% |
| vq_sp_roe | 1 | 0.0262 | 0.0280 | -3.47% | 3.22% | 0.97% | -4.44% | 0.3284 | 22.25% | 55.00% |
