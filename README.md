# PandaAI Factor Exploration: Six Candidate Reports, One Five-Factor Pool, No Alpha Claim

English | [中文](README.zh.md) | [日本語](README.ja.md)

[![License: MIT + CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue)](#license)
[![Verify](https://github.com/ON9z/pandaai-mining-release/actions/workflows/verify.yml/badge.svg)](https://github.com/ON9z/pandaai-mining-release/actions/workflows/verify.yml)
![Release](https://img.shields.io/badge/release-v0.2.5-blue)
![Status](https://img.shields.io/badge/status-exploratory-orange)

Lifecycle: research release v0.2.5 (2027-01-01; dates in UTC+8). Frozen, errata only. Author: Jiadong Lin (林嘉栋), independent researcher; please use GitHub issues for corrections.

> What does a factor-mining competition entry look like from the inside? This repository is the method-and-aggregate record of an exploration on the PandaAI platform. It ships six platform backtest reports covering 56 candidate rows and 31 distinct factor names, plus the submission note for a five-factor "small-cap value" pool (submitted 2026-08-31). The author's own conclusion: the pool is mainly a small-cap (size) beta under the competition's equal-weight-vs-cap-weight benchmark, not a new alpha.

Raw platform results, account data, platform factor IDs, and market data are excluded. Only the aggregate reports and the submission note are published.

Who this is for: readers comparing factor-mining methodology or archiving negative platform results. Do not use it to look for tradable signals: raw payloads and per-batch sample windows are not published, and the same factor can show very different numbers across batches (for example `v_div_yield` +16.44% vs +0.04%).

![PandaAI mining overview](assets/overview.svg)

## TL;DR

- **What was tested.** Six platform backtest reports under a 5-day rebalance, 10 groups, and 0.30% one-way cost — 56 candidate rows in total (31 distinct names). The two initial 15-candidate batches print a multiple-testing reference of `p < 0.0033` (about 0.05/15); the other four reports print `p < 0.0019` or `p < 0.0016`. A submitted pool of five factors (`size` + four value factors).
- **What the reports say.**
  - `size` is the only robust signal in the batches: net excess +23.52% in `candidates_b2` (RankIC −0.044, turnover 6.06%, long Sharpe 0.963, max drawdown 53.88%, monthly win rate 73.33%), +28.81% in `candidates_p1`, +18.32% in `candidates_p2`.
  - The four value factors in the pool are correlated padding added to meet the platform's "≥ 5 valid factors" rule; the equal-weight pool remains size-dominated.
  - Size-neutralization check (`candidates_neutral.report.md`): large-cap value −5.38%, large-cap gross margin −11.96% — the value/gross-margin effects do not survive inside large caps.
  - The submission note's own conclusion: "this is β, not α"; across 348 public fields, only size beta is robust.
  - An addendum dated 2026-09-07 tests two money-flow factors (2 factors × 2 directions × 3 horizons = 12 cells): all 12 FAIL; the pool was kept unchanged.
- **What this does not show.** A new alpha, or an official pool-level score. The reports state that `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics. Raw result files are not shipped, so candidate-level numbers cannot be recomputed from this repository.

## The six reports

Each report has the same header: "Settings: 5-day rebalance, 10 groups, 0.30% one-way cost" and the note that the diagnostics are not official pool-level C metrics.

| Report | Candidates | Multiple-testing reference | Notable rows (net excess unless noted) |
|---|---:|---|---|
| `reports/candidates.report.md` | 15 | p < 0.0033 | best `v_div_yield` +16.44%, `q_roe_adj` +13.57%, `q_net_margin` +12.76%, `v_bm` +12.24%; worst `p_rev5` −48.65% (turnover 86.10%, annual cost 26.04%) |
| `reports/candidates_full.report.md` | 15 | p < 0.0033 | the same 15 names with very different numbers: `v_ev_ebitda` +2.92%, `v_bm` +2.92%, `v_div_yield` +0.04%, `q_roe_adj` −11.30% |
| `reports/candidates_b2.report.md` | 12 | p < 0.0019 | `size` +23.52% (RankIC −0.0441, ICIR −0.1316, turnover 6.06%, long Sharpe 0.9629, max DD 53.88%, monthly win 73.33%); `vq_bm_gross` +4.23% |
| `reports/candidates_neutral.report.md` | 4 | p < 0.0016 | `size_log` +23.53%; `v_bm_small` +18.37% (IC 0.0690, ICIR 0.2729); `v_bm_large` −5.38%; `v_gross_large` −11.96% |
| `reports/candidates_p1.report.md` | 5 | p < 0.0019 | `size` +28.81% (long Sharpe 1.2488, max DD 22.59%, win 71.43%); `vq_bm_gross` +10.75%; `v_comp` +7.27% |
| `reports/candidates_p2.report.md` | 5 | p < 0.0019 | `size` +18.32% (long Sharpe 0.8401, max DD 51.28%); `v_ev_ebit_lyr` +2.62%; `v_bm_ttm` −0.05%; `v_comp` −1.13% |

Totals: 56 rows, 31 distinct factor names. "15 candidates" describes only the two 15-row reports. The two 15-row reports disagree sharply on the same names (e.g., `v_div_yield` +16.44% vs +0.04%); the reports themselves do not state their sample window, so do not quote one batch's figure as "the" result without naming the report.

## The submitted five-factor pool

From `reports/SUBMISSION.md` (dated 2026-08-31; includes a 2026-09-07 money-flow addendum):

| # | Factor | Formula | Direction | 5-day net | RankIC | Turnover |
|---|---|---|---|---:|---:|---:|
| 1 | `size` | `market_cap` | 0 — long small cap | +23.52% | −0.044 | 6.06% |
| 2 | `v_bm_ttm` | `book_to_market_ratio_ttm` | 1 — long high B/M | +2.94% | +0.056 | 4.18% |
| 3 | `v_sp_ttm` | `sp_ratio_ttm` | 1 — long high sales yield | +0.42% | +0.037 | 2.94% |
| 4 | `v_ev_ebit_lyr` | `ev_to_ebitda_lyr` | 0 — long low EV/EBITDA | +3.77% | −0.023 | 2.54% |
| 5 | `v_bm_lf` | `book_to_market_ratio_lf` | 1 — long high B/M (latest filing) | +2.48% | +0.057 | 4.12% |

- **Why five factors?** The platform rule freezes monthly points when a pool has fewer than five valid factors; the four value factors are correlated padding (`v_bm_ttm` and `v_bm_lf` are two versions of B/M). The submission note itself says this is β, not α.
- **Submitted pool settings** (from `SUBMISSION.md`): strategy tag "small-cap value"; pool equal-weight composite (1–99% winsorize → z-score); one-way cost 0.3%; benchmark CSI All Share (中证全指); ST / suspended / limit-locked stocks excluded; pool size ≤ 50 factors; submit before 19:00, can only edit on days 1–3 of each month.
- **Rebalance period:** the submitted pool uses a 10-day rebalance (locked after submission). All candidate backtests above are at 5 days; the submission note says the local 5-year backtests were 5-day and that 10 days was a reasoned recommendation, not locally tested.
- **Author-stated tests in the submission note** (no backing JSON in this repo): 348 public fields show no true alpha, only size beta; removing the smallest 30% market cap cuts size excess from +0.765% (t 8.93) to +0.042% (t 1.42), |ICIR| 0.267 → 0.087.

### Money-flow addendum (2026-09-07): 12 cells, all FAIL

| Factor | Direction | h=5 net | h=10 net | h=20 net | net t range |
|---|---|---:|---:|---:|---|
| `main_net` | long high | −0.69% | −0.86% | −1.25% | −11.9 ~ −10.9 |
| `main_net` | long low | −0.37% | −0.37% | −0.27% | −8.6 ~ −3.0 |
| `super_large` | long high | −0.58% | −0.71% | −0.93% | −11.1 ~ −8.1 |
| `super_large` | long low | −0.40% | −0.49% | −0.61% | −11.9 ~ −8.6 |

The note's conclusion: the two money-flow factors are negative in both directions across all horizons; the existing five-factor pool was kept unchanged.

## What's inside

| Path | What it holds | Start here if you… |
|---|---|---|
| `reports/SUBMISSION.md` | The five-factor pool (formulas, directions, 5-day stats), platform rules memo, the 2026-09-07 money-flow addendum | want the pool and its reasoning |
| `reports/candidates*.report.md` (6 files) | The six platform backtest reports listed above | want the per-batch numbers |
| `docs/DATA_AVAILABILITY.md`, `docs/EXCLUSIONS.md` | What was excluded (raw result payloads/CSVs, accounts, factor IDs, market data) | want the data-availability terms |
| `docs/PRIVACY.md`, `docs/REDACTION_LOG.json`, `docs/SECURITY.md`, `docs/THIRD_PARTY.md` | Redaction record and security/provenance notes | want the hygiene record |
| `verify.py`, `MANIFEST.json` | Stdlib-only package integrity check and per-file SHA-256 manifest | want a one-command check |
| `README.md`, `README.zh.md`, `README.ja.md`, `LICENSE`, `CITATION.cff` | Documentation and citation metadata | want to cite or reuse |

Start with `reports/SUBMISSION.md`, then `reports/candidates_neutral.report.md` (the size-neutralization check), then the batch reports you care about.

## Quick start

The package check works from this repository alone (Python 3.10+, standard library only; CI uses 3.12):

```bash
python -X utf8 verify.py
```

Expected output:

```json
{
  "ok": true,
  "package": "pandaai-mining",
  "files": 25,
  "bytes": 101794,
  "errors": [],
  "error_count": 0
}
```

What it checks: every file against `MANIFEST.json` (SHA-256), forbidden path fragments and file types, and credential/PII text patterns. What it does not do: it does not recompute candidate statistics. A passing check means the package is intact, not that the numbers have been independently replicated.

There is no other executable code in this repository.

## What you can and cannot reproduce

| You can… | You cannot… |
|---|---|
| Read every aggregate table in the six reports | Recompute any candidate statistic: raw platform payloads and CSVs are excluded |
| Re-total the reports: 56 rows, 31 distinct names | Recover the pool's official platform score or account state |
| Read the submission note's rules and conclusions | Treat the report diagnostics as official pool-level C metrics |
| Run `verify.py` to confirm package integrity | Treat `verify.py` passing as a replication |

## Scope and limitations

- **Exploratory and platform-specific.** This is not a replication of the Factor Falsification 42-cell matrix or the MC4 61-factor sweep, and its counts must not be pooled with them.
- **No alpha claim.** The author's own conclusion is that the pool is mainly a size beta under a competition-specific benchmark (equal-weight long vs cap-weight benchmark).
- **Report diagnostics are single-factor diagnostics.** `long_sharpe`, drawdown, and monthly win rate are direction-selected single-factor diagnostics, not official pool-level C metrics.
- **Raw results are excluded.** Without the raw payloads, numbers in the reports cannot be recomputed. Pattern-based redaction is not a guarantee of anonymity (`docs/PRIVACY.md`).
- **Not investment advice.**

## Why this matters

Most public factor write-ups show a winning backtest. This repository publishes the opposite kind of evidence: six platform reports in which the only robust signal is a size beta, and a submitted five-factor pool that the author himself describes as size-dominated. That makes it useful in three ways: as a record of what a real competition backtest output looks like, as an example of reading a result honestly (β not α), and as a warning that platform-specific diagnostics such as `long_sharpe` are not official scores.

## Glossary

| Term | Meaning |
|---|---|
| Candidate | A single factor definition tested by the platform CLI in one report batch |
| Batch / report | One `candidates*.report.md` file (4–15 candidates) |
| Pool | Factors submitted together as a strategy; platform rules cap a pool at 50 factors and freeze monthly points below 5 valid factors. The submission here uses five ("small-cap value" pool) |
| 5-day rebalance, 10 groups | Evaluation settings printed in every report header: 10 decile groups, re-ranked every 5 trading days |
| Net excess | `net_excess_pct` as printed in the report (= `long_excess_pct` − `annual_cost_pct`); the reports state neither the sample window nor the return horizon |
| `long_sharpe`, drawdown, monthly win rate | Direction-selected single-factor diagnostics; explicitly not official pool-level C metrics |
| C metrics | The platform's official pool-level competition score for a submitted pool; these reports do not print it, and the single-factor diagnostics are not a substitute (the submission note mentions competition score components A 20% and C 45%) |
| `p < 0.0033` | Multiple-testing reference printed on the two 15-candidate reports (≈ 0.05/15); other reports print 0.0019 or 0.0016 |
| Size-neutralization | Splitting the universe by market cap to see whether a value/growth factor survives inside large caps |
| beta / alpha | Beta is return explained by a common exposure (here: the small-cap / size factor); alpha is return left over after that exposure. The submission note states the pool is size beta, not alpha |
| RankIC | Rank correlation (Spearman) between factor values and forward returns, averaged over rebalance periods; shown per candidate in `candidates_b2.report.md` (e.g. `size` −0.0441) |
| ICIR | Mean IC divided by its standard deviation across periods (information ratio of the IC); a stability measure, not a return measure |
| Correlated padding | Extra factors added only to satisfy the platform's "≥ 5 valid factors" rule; here the four value factors are correlated with each other (two are B/M variants) and do not add independent alpha |
| Winsorize → z-score | Pool composite preprocessing: clip factor values at the 1st/99th percentiles, then standardize to zero mean and unit variance before equal-weight averaging |
| `p < 0.0019`, `p < 0.0016` | Significance thresholds printed on some reports; the repository does not record their derivation and they cannot be rebuilt from the published artefacts |

## FAQ

<details>
<summary><b>Did this find alpha?</b></summary>

No. The submission note's own conclusion is that the pool is primarily a size (small-cap) beta under the platform's equal-weight-vs-cap-weight benchmark, not a new alpha.
</details>

<details>
<summary><b>How many candidates were tested?</b></summary>

The six reports total 56 candidate rows covering 31 distinct factor names. The "15 candidates" figure applies only to `candidates.report.md` and `candidates_full.report.md`.
</details>

<details>
<summary><b>Why does the pool have four value factors next to size?</b></summary>

The platform rule freezes monthly points when fewer than five valid factors are in the pool. The four value factors are correlated padding (two are B/M variants) and the equal-weight pool remains dominated by size.
</details>

<details>
<summary><b>What rebalance does the submitted pool use?</b></summary>

10 days, locked after submission. All candidate backtests in the reports use a 5-day rebalance; the submission note says the 10-day choice was a reasoned recommendation, not locally tested.
</details>

<details>
<summary><b>What is p < 0.0033?</b></summary>

The multiple-testing reference printed on the two 15-candidate reports (roughly 0.05/15). The other reports print p < 0.0019 or p < 0.0016; the repository does not document how those were derived, and they cannot be rebuilt from the published artefacts (only aggregate report tables remain).
</details>

<details>
<summary><b>Can I recompute the numbers?</b></summary>

Not from this repository. Raw platform result payloads and CSVs are excluded; only aggregate Markdown reports remain.
</details>

<details>
<summary><b>Aren't long_sharpe, drawdown, and win rate official scores?</b></summary>

No. Every report states they are direction-selected single-factor diagnostics, not official pool-level C metrics.
</details>

## Citation

```bibtex
@software{lin_pandaai_mining_2026,
  author  = {Lin, Jiadong},
  title   = {PandaAI Factor Exploration: Six Candidate Reports, One Five-Factor Pool, No Alpha Claim},
  year    = {2026},
  version = {0.2.5},
  url     = {https://github.com/ON9z/pandaai-mining-release},
  note    = {Exploratory platform-specific record; raw results excluded}
}
```

Machine-readable citation metadata is in `CITATION.cff`. No manuscript is attached to this release.

## License

Code is released under the MIT License (`LICENSE`); documentation is released under CC BY 4.0 (`LICENSE-CC-BY-4.0`). Scope, exclusions and disclaimers are in `LICENSING.md`. GitHub detects the root `LICENSE` as MIT.

## Related releases

These four repositories are independent releases from one research programme. Counts are not pooled across them.

| Repository | What it is | Area |
|---|---|---|
| [FinAgent](https://github.com/ON9z/finagent-paper-release) | Paper-trading research prototype for Chinese markets + 28-claim ledger | LLM agents & evaluation governance |
| [RAG Evaluation](https://github.com/ON9z/rag-evaluation-release) | Coverage is not answer correctness: a small RAG evaluation | LLM evaluation & measurement |
| [Factor Falsification](https://github.com/ON9z/factor-falsification-release) | Ten-gate validation of 42 prespecified A-share factor cells: 0 survivors | Factor research |
| PandaAI Mining (this repo) | PandaAI factor-mining exploration: five-factor pool, no alpha claim | Factor research |

The `-release` suffix marks sanitized, versioned public releases of this research programme. An earlier 2026-09-05 snapshot of Factor Falsification is archived at [the legacy snapshot repository](https://github.com/ON9z/factor-falsification-legacy) and is superseded by the `-release` repository. Other work by the same author: [agent-lessons](https://github.com/ON9z/hoh-lun-ong-gow) — failure modes and engineering guidelines for long-horizon AI agent collaboration (active).
