# 技術検証規約

この規約は教材実装の技術的受入を再現可能にし、Part II以降でも同じ検証手順を使えるようにする。技術検証、学術受入、ユーザー承認、公開は別の判定とする。

## 検証の段階

1. **変更章の高速検証**：指定章だけをQuartoで実行レンダリングし、HTML構造とChromiumでの表示・操作を確認する。`--chapters` に章番号を渡す。
2. **公開前の全体検証**：全章を実行レンダリングし、全体HTML検査、全ページ・PC/モバイルのChromium検査を実行する。成功後もmainへのマージ・公開は個別承認に従う。

PRでは変更対象を絞った高速検証を実行する。全体検証はmainへのpush時、または `workflow_dispatch` の `validation_scope=full` で行う。手動実行の `chapters` 入力でPart II以降の対象章を指定できる。

## 対応する検査

| 段階 | 検査 | 目的 |
|---|---|---|
| 共通 | `python -m unittest discover -s tests` | 数学・構造・受入仕様の固定検査 |
| 共通 | `node --check` | JavaScript構文 |
| 共通 | 掲載Pythonセルの実行 | ソース内コードと期待出力の確認 |
| 高速 | `python tests/render_chapters.py --chapters 1,2,3,4,5` | 指定章だけをQuartoで実行レンダリング |
| 高速 | `python tests/check_rendered.py --chapters 1,2,3,4,5` | 指定章の出力HTMLを検査 |
| 高速 | `python tests/check_browser.py --chapters 1,2,3,4,5` | 指定章をChromiumでPC・モバイル検査 |
| 全体 | `quarto render` と引数なしのHTML/ブラウザ検査 | 全章・トップページを公開前に検証 |

## 原稿とCalloutの対応

- 受入対象の原稿チェックポイントを完全なコミットSHAで固定する。CIはそのコミットを取得し、QMDの見出し列・証明数などを直接比較する。承認原稿が別ブランチにあることを理由にテストをskipしない。
- Quarto Calloutの開閉記号 `:::` は単独行に置く。次の問題文と連結すると、意図しないCalloutの入れ子が生じ、閉じた親の中に解答ヘッダーが隠れることがある。
- DOM検査はCalloutの直接のタイトルから親Calloutを特定する。クリック前にCalloutとヘッダーの可視性を確認し、非表示なら30秒待たずその場で失敗させる。
- 最小HTMLフィクスチャで、入れ子のない解答Calloutが外側のCalloutと区別されることをブラウザで検査する。

## 証拠・失敗時の扱い

- `browser-evidence/results.json`、スクリーンショット、Python実行記録、ActionsのRun/Job/Artifact IDを保存し、各受入項目から証拠へ辿れるようにする。
- ソース検査、生成HTML、ブラウザ表示・操作、Actions、デプロイ、公開実画面を別々に記録する。スクリーンショットの自動生成を人手の目視確認とみなさない。
- 失敗ログから原因を特定し、関連する最小HTMLまたは最小入力で検査コードを確認してから再実行する。同一原因での再試行は最大2回。対象除外・期待値緩和で通過扱いにしない。
- CIが成功しても学術受入・ユーザー承認を自動的に完了扱いにしない。検証できない項目は証拠と残課題を記録する。
