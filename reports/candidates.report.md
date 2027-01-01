# PandaAI Factor Research Report

- Candidates: 15; completed: 15; failed: 0
- Settings: 5-day rebalance, 10 groups, 0.30% one-way cost
- Multiple-testing reference: p < 0.0033
- `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- Raw CLI payloads (including `raw_result` paths) were excluded from this release; see `docs/DATA_AVAILABILITY.md`.

| name | direction | rank_ic | ic_ir | long_excess_pct | turnover_pct | annual_cost_pct | net_excess_pct | long_sharpe | long_max_drawdown_pct | long_monthly_win_rate_pct |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| v_div_yield | 1 | 0.0497 | 0.1209 | 18.48% | 6.76% | 2.04% | 16.44% | -0.6012 | 13.03% | 50.00% |
| q_roe_adj | 1 | 0.0202 | 0.1081 | 13.72% | 0.50% | 0.15% | 13.57% | -0.6543 | 11.92% | 25.00% |
| q_net_margin | 1 | 0.0207 | 0.1536 | 12.90% | 0.46% | 0.14% | 12.76% | -0.8120 | 11.88% | 50.00% |
| v_bm | 1 | 0.0739 | 0.1152 | 14.16% | 6.34% | 1.92% | 12.24% | -0.8348 | 14.47% | 50.00% |
| q_oper_margin | 1 | 0.0225 | 0.1464 | 12.36% | 0.43% | 0.13% | 12.23% | -0.8743 | 11.74% | 50.00% |
| g_rev | 1 | -0.0082 | 0.0801 | 10.23% | 1.01% | 0.31% | 9.92% | -0.4787 | 20.35% | 50.00% |
| q_roa | 1 | 0.0128 | 0.1254 | 7.32% | 0.48% | 0.15% | 7.17% | -0.9063 | 13.85% | 25.00% |
| p_low_vol | 0 | -0.0937 | -0.1128 | 13.42% | 23.07% | 6.98% | 6.44% | -0.8953 | 12.54% | 50.00% |
| lv_current_ratio | 1 | -0.0022 | 0.1046 | 6.98% | 2.84% | 0.86% | 6.12% | -0.7059 | 21.65% | 50.00% |
| q_gross_margin | 1 | 0.0063 | 0.0686 | 5.89% | 0.24% | 0.07% | 5.82% | -0.8534 | 16.27% | 50.00% |
| lv_debt_ratio | 0 | 0.0008 | -0.0292 | 5.56% | 2.81% | 0.85% | 4.71% | -0.7765 | 20.95% | 50.00% |
| g_oper_profit | 1 | 0.0054 | -0.0654 | 4.92% | 0.85% | 0.26% | 4.66% | -0.6634 | 18.89% | 50.00% |
| g_np | 1 | 0.0026 | -0.0152 | 2.95% | 0.72% | 0.22% | 2.73% | -0.7173 | 19.39% | 50.00% |
| v_ev_ebitda | 0 | -0.0175 | 0.1520 | -15.67% | 4.64% | 1.40% | -17.07% | -1.3554 | 29.98% | 25.00% |
| p_rev5 | 0 | 0.0236 | 0.0959 | -22.61% | 86.10% | 26.04% | -48.65% | -1.0272 | 34.36% | 25.00% |
