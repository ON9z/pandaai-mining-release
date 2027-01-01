# PandaAI 因子探索：六份候选报告、一个五因子池、不声称 alpha

[English](README.md) | 中文 | [日本語](README.ja.md)

[![License: MIT + CC BY 4.0](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue)](#许可)
[![Verify](https://github.com/ON9z/pandaai-mining-release/actions/workflows/verify.yml/badge.svg)](https://github.com/ON9z/pandaai-mining-release/actions/workflows/verify.yml)
![Release](https://img.shields.io/badge/release-v0.2.4-blue)
![Status](https://img.shields.io/badge/status-exploratory-orange)

生命周期： 研究发布 v0.2.4（2027-01-01；日期口径 UTC+8）。已冻结，仅接受勘误。作者： Jiadong Lin（林嘉栋），独立研究者；勘误请走 GitHub issues。

> 一次因子挖掘竞赛的参赛记录，从内部看是什么样？ 这个仓库是 PandaAI 平台上一次探索的方法与聚合记录：六份平台回测报告（共 56 行候选、31 个不同的因子名），以及一份 五因子“小市值价值”池 的提交说明（提交日期 2026-08-31）。作者自己的结论是：在比赛“等权对市值加权”的基准下，这个池子主要是小市值（size）β，不是新的 alpha。

平台原始结果、账户数据、平台因子 ID 和市场数据都没有发布；这里只有聚合报告和提交说明。

适合谁：比较因子挖掘方法、或归档平台负结果的读者。不要用它寻找可交易信号：平台原始结果与各批次样本区间未发布，同一因子在不同报告里数值可能相差很大（例如 `v_div_yield` +16.44% 与 +0.04%）。

![PandaAI 因子挖掘总览](assets/overview.svg)

## 先看结论

- **测了什么。** 六份平台回测报告，口径是 5 日调仓、10 组、单边 0.30% 成本，共 56 行候选（31 个不同因子名）。头两批 15 候选的报告印着多重检验参考线 `p < 0.0033`（约 0.05/15）；另外四份报告印的是 `p < 0.0019` 或 `p < 0.0016`。提交的是一个五因子池（`size` + 四个价值因子）。
- **报告说了什么。**
  - `size` 是各批里唯一稳健的信号：`candidates_b2` 净超额 +23.52%（RankIC −0.044、换手 6.06%、long Sharpe 0.963、最大回撤 53.88%、月胜率 73.33%）；`candidates_p1` +28.81%；`candidates_p2` +18.32%。
  - 池里四个价值因子是为了满足平台“有效因子 ≥ 5 个”规则而加进来的高相关 padding；等权合成后仍由 size 主导。
  - 市值中性化检验（`candidates_neutral.report.md`）：大盘价值 −5.38%、大盘高毛利 −11.96%——价值/毛利的效应在大盘股里站不住。
  - 提交说明自己的结论：“这是 β 不是 α”；348 个公开字段里只有 size β 稳健。
  - 2026-09-07 的补测：两个资金流因子（2 因子 × 2 方向 × 3 持有期 = 12 格）全部 FAIL；五因子池维持不变。
- **它不能说明什么。** 不能说明找到了新 alpha，也不能代表官方 pool 级分数。每份报告都写明：`long_sharpe`、回撤、月胜率是方向选定的单因子诊断指标，不是官方 pool 级 C 指标。原始结果文件没有发布，所以报告里的候选级数字无法只靠这个仓库复算。

## 六份报告

每份报告的表头相同：“Settings: 5-day rebalance, 10 groups, 0.30% one-way cost”，并注明这些诊断指标不是官方 pool 级 C 指标。

| 报告 | 候选数 | 多重检验参考线 | 值得注意的行（除注明外为净超额） |
|---|---:|---|---|
| `reports/candidates.report.md` | 15 | p < 0.0033 | 最好 `v_div_yield` +16.44%、`q_roe_adj` +13.57%、`q_net_margin` +12.76%、`v_bm` +12.24%；最差 `p_rev5` −48.65%（换手 86.10%、年成本 26.04%） |
| `reports/candidates_full.report.md` | 15 | p < 0.0033 | 同样 15 个名字，数字差很多：`v_ev_ebitda` +2.92%、`v_bm` +2.92%、`v_div_yield` +0.04%、`q_roe_adj` −11.30% |
| `reports/candidates_b2.report.md` | 12 | p < 0.0019 | `size` +23.52%（RankIC −0.0441、ICIR −0.1316、换手 6.06%、long Sharpe 0.9629、最大回撤 53.88%、月胜率 73.33%）；`vq_bm_gross` +4.23% |
| `reports/candidates_neutral.report.md` | 4 | p < 0.0016 | `size_log` +23.53%；`v_bm_small` +18.37%（IC 0.0690、ICIR 0.2729）；`v_bm_large` −5.38%；`v_gross_large` −11.96% |
| `reports/candidates_p1.report.md` | 5 | p < 0.0019 | `size` +28.81%（Sharpe 1.2488、最大回撤 22.59%、月胜率 71.43%）；`vq_bm_gross` +10.75%；`v_comp` +7.27% |
| `reports/candidates_p2.report.md` | 5 | p < 0.0019 | `size` +18.32%（Sharpe 0.8401、最大回撤 51.28%）；`v_ev_ebit_lyr` +2.62%；`v_bm_ttm` −0.05%；`v_comp` −1.13% |

合计：56 行、31 个不同因子名。“15 个候选”只适用于那两份 15 行的报告。两份 15 行报告在相同因子名上的数字差别很大（例如 `v_div_yield` +16.44% 对 +0.04%）；报告本身没有写样本区间，所以引用时务必带上报告名，不要把某一批的数字说成“那个”结果。

## 提交的五因子池

来源：`reports/SUBMISSION.md`（日期 2026-08-31；含 2026-09-07 的资金流补测）。

| # | 因子 | 公式 | 方向 | 5 日净收益 | RankIC | 换手 |
|---|---|---|---|---:|---:|---:|
| 1 | `size` | `market_cap` | 0——做多小市值 | +23.52% | −0.044 | 6.06% |
| 2 | `v_bm_ttm` | `book_to_market_ratio_ttm` | 1——做多高 B/M | +2.94% | +0.056 | 4.18% |
| 3 | `v_sp_ttm` | `sp_ratio_ttm` | 1——做多高销售收益率 | +0.42% | +0.037 | 2.94% |
| 4 | `v_ev_ebit_lyr` | `ev_to_ebitda_lyr` | 0——做多低 EV/EBITDA | +3.77% | −0.023 | 2.54% |
| 5 | `v_bm_lf` | `book_to_market_ratio_lf` | 1——做多高 B/M（最新财报口径） | +2.48% | +0.057 | 4.12% |

- **为什么是 5 个因子？** 平台规则规定有效因子少于 5 个时当月积分冻结；四个价值因子是相关 padding（`v_bm_ttm` 与 `v_bm_lf` 是 B/M 的两个口径）。提交说明自己说这是 β 不是 α。
- **提交池的设置**（来自 `SUBMISSION.md`）：风格标签“小市值价值”；池内等权合成（1–99% Winsorize → Z-score）；单边成本 0.3%；基准中证全指；剔除 ST/停牌/一字板；池因子数 ≤ 50；每日 19:00 前提交计入当天，提交后仅每月 1–3 日可改。
- **调仓周期：** 提交的池子用 10 日 调仓（提交后锁定不可改）。上面所有候选回测都是 5 日 口径；提交说明写了本地 5 年回测全是 5 日口径，10 日是推理推荐、未实测。
- **提交说明里的作者自述检验**（仓库内没有对应的 JSON）：348 个公开字段里没有真 alpha，只有 size β 稳健；剔除最小 30% 市值后，size 超额从 +0.765%（t 8.93）掉到 +0.042%（t 1.42），|ICIR| 0.267 → 0.087。

### 资金流补测（2026-09-07）：12 格全部 FAIL

| 因子 | 方向 | h=5 净超额 | h=10 净超额 | h=20 净超额 | 净 t 区间 |
|---|---|---:|---:|---:|---|
| `main_net` | 做多高值 | −0.69% | −0.86% | −1.25% | −11.9 ~ −10.9 |
| `main_net` | 做多低值 | −0.37% | −0.37% | −0.27% | −8.6 ~ −3.0 |
| `super_large` | 做多高值 | −0.58% | −0.71% | −0.93% | −11.1 ~ −8.1 |
| `super_large` | 做多低值 | −0.40% | −0.49% | −0.61% | −11.9 ~ −8.6 |

补测结论：两个资金流因子在所有持有期、两个方向都是负的；原有五因子池保持不变。

## 仓库里有什么

| 路径 | 内容 | 适合谁先看 |
|---|---|---|
| `reports/SUBMISSION.md` | 五因子池（公式、方向、5 日统计）、平台规则备忘、2026-09-07 资金流补测 | 想看池子和推理过程的人 |
| `reports/candidates*.report.md`（6 份） | 上面列出的六份平台回测报告 | 想看各批数字的人 |
| `docs/DATA_AVAILABILITY.md`、`docs/EXCLUSIONS.md` | 排除了什么（原始结果载荷/CSV、账户、因子 ID、市场数据） | 想看数据可用性说明的人 |
| `docs/PRIVACY.md`、`docs/REDACTION_LOG.json`、`docs/SECURITY.md`、`docs/THIRD_PARTY.md` | 脱敏记录与安全/来源说明 | 想看合规记录的人 |
| `verify.py`、`MANIFEST.json` | 只用标准库的包完整性检查与逐文件 SHA-256 清单 | 想一条命令自检的人 |
| `README.md`、`README.zh.md`、`README.ja.md`、`LICENSE`、`CITATION.cff` | 文档与引用元数据 | 想引用或复用的人 |

建议先看 `reports/SUBMISSION.md`，再看 `reports/candidates_neutral.report.md`（市值中性化检验），最后按兴趣看各批报告。

## 快速开始

包检查只靠本仓库就能跑（Python 3.10+，只用标准库；CI 用 3.12）：

```bash
python -X utf8 verify.py
```

预期输出（实测）：

```json
{
  "ok": true,
  "package": "pandaai-mining",
  "files": 24,
  "bytes": 100235,
  "errors": [],
  "error_count": 0
}
```

它检查什么：逐文件对照 `MANIFEST.json`（SHA-256）、禁止的路径片段与文件类型、凭据与 PII 文本模式。它不做什么：不重算任何候选统计。检查通过只表示包完整，不代表这些数字被独立复现过。

仓库里没有别的可执行代码。

## 你能复现什么、不能复现什么

| 可以 | 不可以 |
|---|---|
| 阅读六份报告里的每一张聚合表 | 重算任何候选统计：平台原始载荷与 CSV 已排除 |
| 重新汇总六份报告：56 行、31 个不同因子名 | 恢复池子的官方平台分数或账户状态 |
| 阅读提交说明里的规则与结论 | 把报告里的诊断指标当作官方 pool 级 C 指标 |
| 运行 `verify.py` 确认包完整性 | 把 `verify.py` 通过当作复现 |

## 范围与局限

- **探索性、平台特定。** 它不是 Factor Falsification 42 单元矩阵或 MC4 61 因子普查的复现，计数也不能和它们合并。
- **不声称 alpha。** 作者自己的结论是：在比赛特定的基准（等权多头对市值加权基准）下，这个池子主要是 size β。
- **报告里的诊断是单因子诊断。** `long_sharpe`、回撤、月胜率是方向选定的单因子诊断指标，不是官方 pool 级 C 指标。
- **原始结果已排除。** 没有原始载荷，报告里的数字就无法复算。基于模式的脱敏不保证匿名（`docs/PRIVACY.md`）。
- **不是投资建议。**

## 为什么值得关注

公开的因子文章大多展示一个赚钱的回测。这个仓库发布的是相反方向的证据：六份平台报告里唯一稳健的信号是小市值 β，作者自己提交的五因子池也被他描述为 size 主导。它的价值有三点：记录了一份真实竞赛回测输出的样子；示范了如实读结果（是 β 不是 α）；以及提醒 `long_sharpe` 这类平台特有诊断指标不是官方评分。

## 术语表

| 术语 | 含义 |
|---|---|
| 候选（candidate） | 平台 CLI 在一份报告批次里测试的单个因子定义 |
| 批次 / 报告 | 一份 `candidates*.report.md` 文件（4–15 个候选） |
| 池（pool） | 一起提交作为策略的因子集合；平台规则上限 50 个因子，有效因子少于 5 个时当月积分冻结；本次提交用 5 个（“小市值价值”池） |
| 5 日调仓、10 组 | 每份报告表头的评估口径：分 10 组、每 5 个交易日重新排名 |
| 净超额 | 报告印出的 `net_excess_pct`（= `long_excess_pct` − `annual_cost_pct`）；报告没有写样本区间，也没有写收益区间 |
| `long_sharpe`、回撤、月胜率 | 方向选定的单因子诊断指标；报告明确说不是官方 pool 级 C 指标 |
| C 指标 | 平台对已提交因子池给出的官方 pool 级竞赛评分；这些报告没有印出它，单因子诊断指标不能替代（提交说明提到竞赛评分里的 A 分 20%、C 分 45%） |
| `p < 0.0033` | 两份 15 候选报告印出的多重检验参考线（约 0.05/15）；其余报告印 0.0019 或 0.0016 |
| 市值中性化 | 按市值拆分全集，看价值/成长因子在大盘股内部是否还成立 |
| beta / alpha | β 是由共同暴露（这里是市值 / size 因子）解释的收益；α 是扣除该暴露后剩下的收益。提交说明写明该池是 size β 而不是 α |
| RankIC | 因子值与未来收益之间的秩相关（Spearman），在调仓期上取平均；见 `candidates_b2.report.md` 各候选（如 `size` −0.0441） |
| ICIR | 各期 IC 的均值除以标准差（IC 的信息比率）；衡量稳定性，不衡量收益 |
| 相关填充（correlated padding） | 仅为满足平台「有效因子 ≥ 5」规则而加入的因子；这里的四个价值因子彼此相关（两个是 B/M 的不同版本），不提供独立 α |
| Winsorize → z-score | 因子池等权合成前的预处理：把因子值在第 1/99 百分位截尾，再标准化为零均值、单位方差 |
| `p < 0.0019`、`p < 0.0016` | 部分报告印出的显著性阈值；仓库未记录其推导过程，无法从发布物重建 |

## 常见问题

<details>
<summary><b>这次找到 alpha 了吗？</b></summary>

没有。提交说明自己的结论是：在平台“等权对市值加权”的基准下，这个池子主要是小市值 β，不是新 alpha。
</details>

<details>
<summary><b>一共测了多少个候选？</b></summary>

六份报告合计 56 行候选、31 个不同因子名。“15 个候选”只适用于 `candidates.report.md` 和 `candidates_full.report.md`。
</details>

<details>
<summary><b>为什么池里除了 size 还要放四个价值因子？</b></summary>

平台规则规定有效因子少于 5 个时当月积分冻结。四个价值因子是高相关 padding（其中两个是 B/M 的不同口径），等权合成后池子仍由 size 主导。
</details>

<details>
<summary><b>提交的池子用什么调仓周期？</b></summary>

10 日，提交后锁定。报告里的所有候选回测都是 5 日调仓；提交说明写明 10 日是推理推荐、未在本地实测。
</details>

<details>
<summary><b>p < 0.0033 是什么？</b></summary>

两份 15 候选报告印出的多重检验参考线（大致是 0.05/15）。其余报告印的是 p < 0.0019 或 p < 0.0016；仓库没有说明这两个值怎么来的，也无法从发布物重建（只剩汇总报告表）。
</details>

<details>
<summary><b>我能复算这些数字吗？</b></summary>

只靠这个仓库不行。平台原始结果载荷和 CSV 已排除，只剩聚合的 Markdown 报告。
</details>

<details>
<summary><b>long_sharpe、回撤、月胜率是官方分数吗？</b></summary>

不是。每份报告都写明：它们是方向选定的单因子诊断指标，不是官方 pool 级 C 指标。
</details>

## 引用

```bibtex
@software{lin_pandaai_mining_2026,
  author  = {Lin, Jiadong},
  title   = {PandaAI Factor Exploration: Six Candidate Reports, One Five-Factor Pool, No Alpha Claim},
  year    = {2026},
  version = {0.2.4},
  url     = {https://github.com/ON9z/pandaai-mining-release},
  note    = {Exploratory platform-specific record; raw results excluded}
}
```

机器可读的引用元数据在 `CITATION.cff`。本次发布没有附带论文。

## 许可

代码采用 MIT License（`LICENSE`）；文档采用 CC BY 4.0（`LICENSE-CC-BY-4.0`）。适用范围、排除项与免责声明见 `LICENSING.md`。GitHub 会把根目录 `LICENSE` 识别为 MIT。

## 相关发布

这四个仓库是同一个研究计划的独立发布；数字不能跨仓库合并。

| 仓库 | 是什么 | 方向 |
|---|---|---|
| [FinAgent](https://github.com/ON9z/finagent-paper-release) | 中国金融市场的纸面交易研究原型 + 28 条主张台账 | LLM 智能体与评测治理 |
| [RAG 评测](https://github.com/ON9z/rag-evaluation-release) | 检索覆盖不等于答案正确：一次小型 RAG 评测 | LLM 评测与测量 |
| [Factor Falsification](https://github.com/ON9z/factor-falsification-release) | 42 个预设 A 股因子单元的十道闸门验证：0 个存活 | 因子研究 |
| PandaAI Mining（本仓库） | PandaAI 因子挖掘探索：五因子池，不声称 alpha | 因子研究 |

`-release` 后缀表示本研究计划的脱敏、带版本的公开发布。Factor Falsification 的更早快照（2026-09-05）已归档于[遗留快照仓库](https://github.com/ON9z/factor-falsification-legacy)，已被 `-release` 仓库取代。同一作者的其他工作：[agent-lessons](https://github.com/ON9z/hoh-lun-ong-gow) —— 长程 AI Agent 协作的失效模式与工程准则（活跃维护）。
