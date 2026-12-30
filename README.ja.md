# PandaAI ファクター探索：15 候補、5 ファクターのプール、alpha は主張しない

[English](README.md) | [中文](README.zh.md) | **日本語**

![License](https://img.shields.io/badge/license-MIT%20%2B%20CC%20BY%204.0-blue) ![verify](https://img.shields.io/badge/verify.py-passing-brightgreen) ![status](https://img.shields.io/badge/status-exploratory-orange)

PandaAI のファクター探索・コンペでの手法と集計の記録です（提出日 2026-08-31）。データ類は `reports/SUBMISSION.md` と 6 本の集計 `*.report.md` に限り、プラットフォームの factor ID、口座、生の結果ペイロード、市場データは含みません。

## レポートが言っていること
- 15 候補を 5 日リバランス、10 グループ、片道 0.30% コストで評価。多重検定の参考線は p < 0.0033（およそ 0.05/15）。
- 提出文書では、最低ファクター数を満たすために組んだ 5 ファクターの「小型バリュー」プールを説明しています。レポート自身の結論は、コンペ固有の、均等加重と時価総額加重を比較するベンチマークでは、主に小型株ベータであり、新しい alpha ではないというものです。
- レポートは、診断指標（`long_sharpe`、ドローダウン、月間勝率）が公式のプールレベル C 指標（提出プールに対するプラットフォームのコンペスコア）ではないと明記しています。
- プラットフォームの 24 桁 16 進 ID は伏せています。生の結果ファイルは公開していないため、レポート内の候補単位の数値はこのリポジトリだけでは再計算できません。

## 中身
- `reports/SUBMISSION.md`、`reports/candidates*.report.md`、`README.md` / `README.zh.md` / `README.ja.md`、`LICENSE`、`MANIFEST.json`、`verify.py`。
- パッケージ確認：`python -X utf8 verify.py`（Python 3.10 以上、標準ライブラリのみ）は、manifest のハッシュ、禁止されたファイル種別・パス、認証情報・PII パターンを検査し、JSON（`ok: true`、ファイル数、バイト数、errors）を出力します。検索指標や judge スコアの再計算はしません。緑のバッジはパッケージが壊れていないという意味で、科学的な再現を意味しません。

## 範囲
探索的かつプラットフォーム固有です。factor-falsification のマトリクスや MC4 サーベイの再現ではなく、件数を合算してはいけません。コードは MIT、文書は CC BY 4.0 です。
関連：[RAG 評価](https://github.com/ON9z/rag-evaluation-release) · [FinAgent](https://github.com/ON9z/finagent-paper-release) · [factor-falsification](https://github.com/ON9z/factor-falsification-release)。
