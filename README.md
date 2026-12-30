# PandaAI Factor Exploration: 15 Candidates, a Five-Factor Pool, and No Alpha Claim

**English** | [中文](README.zh.md) | [日本語](README.ja.md)

![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue) ![verify](https://img.shields.io/badge/verify.py-passing-brightgreen) ![status](https://img.shields.io/badge/status-exploratory-orange)

A method-and-aggregate record of a PandaAI factor-mining and competition exploration (submission dated 2026-08-31). Data artifacts are limited to `reports/SUBMISSION.md` and six aggregate `*.report.md` files; platform factor IDs, accounts, raw result payloads, and market data are excluded.

## What the reports say
- 15 candidates were evaluated under a 5-day rebalance, 10 groups, and 0.30% one-way cost. The multiple-testing reference is p < 0.0033 (roughly 0.05/15).
- The submission describes a five-factor "small-cap value" pool built to satisfy a minimum-factor rule. The report's own conclusion is that the result is mainly a size beta under a competition-specific benchmark comparing equal weight with cap weight, not a new alpha.
- The report states that its diagnostics (`long_sharpe`, drawdown, monthly win rate) are not official pool-level C metrics (the platform's competition score for a submitted pool).
- Platform 24-hex IDs are redacted. Raw result files are not shipped, so the candidate-level numbers in the reports cannot be recomputed from this repository.

## What is inside
- `reports/SUBMISSION.md`; `reports/candidates*.report.md`; `README.md` / `README.zh.md` / `README.ja.md`; `LICENSE`; `MANIFEST.json`; `verify.py`.
- Package check: `python -X utf8 verify.py` (Python 3.10+, standard library only) checks the manifest hashes, forbidden file types/paths, and secret/PII patterns. It prints a JSON result (`ok: true`, file count, byte count, errors). It does not recompute retrieval metrics or judge scores; the green badge means the package is intact, not that the science has been independently replicated.

## Scope
Exploratory and platform-specific. It is not a replication of the factor-falsification matrix or the MC4 sweep, and its counts should not be pooled with them. Code is MIT; documentation is CC BY 4.0.
Related: [RAG evaluation](https://github.com/ON9z/rag-evaluation-release) · [FinAgent](https://github.com/ON9z/finagent-paper-release) · [factor-falsification](https://github.com/ON9z/factor-falsification-release).
