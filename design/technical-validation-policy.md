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

## 2026-12-09 改訂：CIの責務と記録

- CIはレンダリング、リンク、実行可能コード、表示、操作、数値、重大なレイアウト崩れ、回帰を検証する。数学的同値性・証明・教育的品質は承認原稿との独立レビューで確認する。LaTeXの一般的なパーサーをCIで独自実装しない。図5.4は著者が定義した安定したアンカーで実数式の可視性と操作前後の保持を検証し、数値・曲線は独立式で検算する。
- 例外記録と数値検算の変数を分離し、失敗時にDOM、スクリーンショット、例外、console error、request failureを保存する。後二者は診断情報であり、未捕捉例外のゲートは維持する。
- 限定検証と全体回帰の成果物を別ディレクトリに保存する。PR #5では限定成功後に全56章を検証し、mainへのマージ前に両方の成功を確認する。build/deployの名称・条件を維持する。
- GitHubのpull_request paths-ignoreはPR全体の変更に適用されるため、コード差分があるPRで記録だけを追記しても再起動し得る。進捗のみの更新は原稿管理ブランチ authoring/content-expansion に記録し、実装ブランチでは次の技術変更と同じコミットにまとめる。必須チェックをskipして緑扱いしない。
- 通常ChatGPTとGitHub連携・Actionsで実装、検証、公開を行う。Work/Codexは使用しない。章承認とPart単位公開、学術受入は従来どおり分離する。


## 2026-12-09 変更影響ベースのCI（ユーザー承認済み方針・実装候補）

以下は従来の一律全章ブラウザー検証を置き換える。数学・教育・視覚・数値・操作の品質基準は維持する。

- PRとmainの実際のGit差分を分類し、変更章・参照範囲が証明できるPart専用資産のみを詳細ブラウザー検証。章追加削除・共通CSS/JS・Quarto・検査コード・影響不明・比較SHA取得不能は保守的に全体検証。専用資産の参照先を確認できない場合も全体へ。固定Part Iブランチ名による強制条件を撤廃。
- mainは公開用全書Quarto renderと全章HTML検査を維持。詳細ブラウザーは影響章とトップページのみ（全体影響時は従来どおり全章）。PRでは対象章のみrenderし、全体影響時のみ全書render。全書生成と全書詳細検査を分離。手動診断は公開せず、全体検査を明示選択可能。
- 共通スタイルのPart限定変更は専用ファイル・章限定読み込みへの分離を先に検討する。グローバル変更は実際の依存範囲が確認できない限り全体検証。影響が特定できる場合に限り、対象外はHTML・代表画面の軽量検証で足りるか判断し記録する。今回の実装候補はグローバルCSSを自動軽量化しない。
- 実行前に必要な証拠・影響範囲・重複実行・時間コストを自ら評価する。固定待機・大型成果物・重複レンダリング・不要再実行を観察し、品質を損なわない改善を提案し実装する。成功証拠は同一対象・同一仕様と確認できる場合のみ再利用。変更により既存証拠が無効化される範囲を記録。新構成の初回はCI自体の変更なので全体検証が必要。必須チェックの迂回禁止。Runの実測時間で比較し、短縮を未計測のまま断定しない。
- build/deployのジョブ名、main pushのみ公開、証拠保存、既存検査内容は維持する。承認原稿SHA・見出し等の固定条件は原稿承認時に同期する。


## Step 8 initial implementation

Full browser checks partition the 114 pairs into 12 priority (homepage and Part I) and 102 remaining pairs. They do not overlap. If the priority group fails, the remaining group is skipped and the gate fails. Full HTML render and Python checks remain. Evidence files use distinct directories. Part I scoped style is injected only by assets/part-i-figures.js. Current workflow and test infrastructure changes require the initial conservative full scope. Main push also falls back to full when the infrastructure diff is present; reuse of a previous run requires trustworthy exact-artifact equivalence and is not implemented here. Measure actual durations before further optimization.
