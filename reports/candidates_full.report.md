# PandaAI Factor Research Report

- Candidates: 15; completed: 15; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0033
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Raw CLI payloads (including `raw_result` paths) were excluded from this release; see `docs/DATA_AVAILABILITY.md`.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v_ev_ebitda | 0 | -0.0135 | -0.0955 | 4.10% | 3.89% | 1.18% | 2.92% | 0.4387 | 48.80% | 63.33% |
| v_bm | 1 | 0.0572 | 0.1263 | 4.18% | 4.17% | 1.26% | 2.92% | 0.6234 | 22.86% | 61.67% |
| v_div_yield | 1 | 0.0268 | 0.0270 | 1.19% | 3.79% | 1.15% | 0.04% | 0.5603 | 18.21% | 61.67% |
| lv_debt_ratio | 0 | 0.0012 | -0.0024 | -0.04% | 1.48% | 0.45% | -0.49% | 0.3229 | 45.28% | 58.33% |
| lv_current_ratio | 1 | -0.0027 | -0.0362 | -0.80% | 1.60% | 0.48% | -1.28% | 0.2976 | 48.46% | 56.67% |
| g_rev | 1 | -0.0055 | -0.0613 | -2.69% | 2.87% | 0.87% | -3.56% | 0.2818 | 54.02% | 50.00% |
| q_gross_margin | 1 | -0.0090 | -0.1002 | -4.72% | 0.78% | 0.24% | -4.96% | 0.2158 | 37.11% | 55.00% |
| g_oper_profit | 1 | -0.0023 | -0.0829 | -3.87% | 3.72% | 1.12% | -4.99% | 0.2228 | 48.20% | 50.00% |
| g_np | 1 | -0.0026 | -0.0527 | -4.03% | 3.68% | 1.11% | -5.14% | 0.2186 | 48.40% | 48.33% |
| q_net_margin | 1 | -0.0032 | -0.0232 | -7.91% | 1.24% | 0.37% | -8.28% | 0.1231 | 38.82% | 51.67% |
| q_oper_margin | 1 | -0.0029 | -0.0213 | -7.92% | 1.22% | 0.37% | -8.29% | 0.1261 | 37.09% | 51.67% |
| p_low_vol | 0 | -0.0755 | -0.1766 | -1.26% | 25.79% | 7.80% | -9.06% | 0.4997 | 21.76% | 60.00% |
| q_roe_adj | 1 | -0.0031 | -0.0857 | -10.83% | 1.55% | 0.47% | -11.30% | 0.0144 | 50.35% | 46.67% |
| q_roa | 1 | -0.0068 | -0.1358 | -11.01% | 1.72% | 0.52% | -11.53% | -0.0054 | 54.98% | 41.67% |
| p_rev5 | 0 | -0.0269 | -0.2163 | -3.88% | 87.57% | 26.48% | -30.36% | 0.1918 | 42.57% | 53.33% |
