# PandaAI 因子探索：15 个候选、5 因子池，不声称 alpha

[English](README.md) | **中文** | [日本語](README.ja.md)

![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue) ![verify](https://img.shields.io/badge/verify.py-passing-brightgreen) ![status](https://img.shields.io/badge/status-exploratory-orange)

这是一次 PandaAI 因子挖掘与竞赛探索的方法和聚合记录（提交日期 2026-08-31）。数据类文件只保留 `reports/SUBMISSION.md` 和六份聚合 `*.report.md`；平台 factor ID、账户、原始 result 载荷和市场数据都不在其中。

## 报告说了什么
- 15 个候选，按 5 日调仓、10 组、单边 0.30% 成本评估；多重检验参考线是 p < 0.0033（大致相当于 0.05/15）。
- 提交说明里是一个五因子“小市值价值”池，为满足最低因子数规则而拼成。报告自己的结论是：在平台特定的、比较等权与市值加权的基准下，这主要是小市值 β，不是新 alpha。
- 报告明确说它的诊断指标（`long_sharpe`、回撤、月胜率）不是官方 pool 级 C 指标（平台给提交池的竞赛分数）。
- 平台 24 位十六进制 ID 已脱敏。原始 result 文件不发布，所以报告里的候选级数字无法仅靠这个仓库重算。

## 仓库里有什么
- `reports/SUBMISSION.md`；`reports/candidates*.report.md`；`README.md` / `README.zh.md` / `README.ja.md`；`LICENSE`；`MANIFEST.json`；`verify.py`。
- 包检查：`python -X utf8 verify.py`（Python 3.10+，只用标准库）检查 manifest 哈希、禁止的文件类型/路径、凭据与 PII 模式，并打印 JSON 结果（`ok: true`、文件数、字节数、errors）。它不重算检索指标或 judge 分数；绿色徽章只表示这个包完整，不代表科学结论已被独立复现。

## 边界
探索性、平台特定；不是 factor-falsification 矩阵或 MC4 普查的复现，计数不要和它们合并。代码 MIT，文档 CC BY 4.0。
相关：[RAG 评测](https://github.com/ON9z/rag-evaluation-release) · [FinAgent](https://github.com/ON9z/finagent-paper-release) · [factor-falsification](https://github.com/ON9z/factor-falsification-release)。
