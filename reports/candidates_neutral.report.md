# PandaAI Factor Research Report

- Candidates: 4; completed: 4; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0016
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Raw CLI payloads (including `raw_result` paths) were excluded from this release; see `docs/DATA_AVAILABILITY.md`.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| size_log | 0 | -0.0441 | -0.2116 | 25.37% | 6.08% | 1.84% | 23.53% | 0.9625 | 53.93% | 73.33% |
| v_bm_small | 1 | 0.0690 | 0.2729 | 20.47% | 6.95% | 2.10% | 18.37% | 0.9224 | 46.38% | 71.67% |
| v_bm_large | 1 | 0.0084 | -0.0757 | -4.70% | 2.25% | 0.68% | -5.38% | 0.2898 | 18.08% | 58.33% |
| v_gross_large | 1 | -0.0339 | -0.2228 | -11.25% | 2.36% | 0.71% | -11.96% | -0.0212 | 50.64% | 40.00% |
