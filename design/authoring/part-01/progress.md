# Phase B Step 7 — 進捗記録

更新日：2026-12-09
対象：PR #5、branch release/phase-b-step7

## 現在のチェックポイント

- 検査設計コミット：15e0ee619b147cb58e9bf57ef3bb4509fedb2f24
- Run #209：ID 48278636352、失敗（変数衝突）。Run #210：ID 48279190279、同一失敗。
- Run #12診断fixture：ID 48254040331、artifact 16259494764。成功証拠は保持。fixtureの結果を実教材受入とは扱わない。
- Run #206〜#208はいずれもChapter 5の数式ソース文字列を特定のLaTeX表記で比較したブラウザー検査で失敗。Run #208の実ソースは \sqrt{(2t^2+(9-2t)^2)/3} で、検査が要求した \frac 表記と異なっていた。同じ実装仕様で再実行せず、ソースを数値評価する同値判定へ一括変更した。

## 今回の検査設計

- 数学的同値性：制限された算術LaTeXを安全に評価し、複数の代表点で既知のRMSE曲線と照合。slash、\frac、\dfrac、\tfrac、平方根の1/2乗表記を事前テスト。
- 表示：数式ソース判定とは別に、描画要素が画面上で可視か、寸法があり、読めるテキストがあるかを検査。
- 動的結果：初期・中間・最大値、MAE/RMSE、誤差配列、グラフの選択点と座標、Play/Pause/Resetを検査。
- MathJax内部タグ名への参照を除去し、一般的な教材ラッパー、可視性、教材が持つ状態属性を使う。
- 第1〜5章の教材ソースと既存検査条件を照合。図・解答・キャプションの個数、表示仕様、相互参照などに明らかな不整合がないことを確認してからRun #209を開始。

## 有効な成功証拠

- Run #12の診断fixture：PC/390pxの数式表示と図操作の成功。artifactにスクリーンショット・結果JSONを保持。
- Run #209：GitHub Actionsの単体テスト、掲載Pythonセル検査、JavaScript構文検査が成功（限定Quarto render開始時点）。
- 以前の受入記録にある掲載Python 17/17、図5.6の独立MAE/MAPE再計算4/4などを保持。

## 全44項目の状態

実装記録は維持。現時点で全44項目を最終受入とはしていない。U25にはRun #12のfixture診断成功を記し、実教材ページ受入と区別する。第1〜5章の実ページ証拠および全56章回帰が完了した時点で、証拠が対応する項目だけを更新する。

## 次の判定点

1. Run #209の第1〜5章Quarto、HTML、Chromium結果を確認。
2. 限定検証が成功した場合、同じRun内の全56章 render、HTML、Chromium回帰を待つ。
3. 新しい失敗があればartifact/log/スクリーンショットを保存し、原因を記録して停止。同じ原因の再実行はしない。
4. 受入マトリクスと本記録、design/RECOVERY_PROMPT.mdを証拠に合わせて更新。
5. PR #5は未マージ。mainへのマージ・再公開は別途承認待ち。


## 2026-12-09 通常ChatGPT移管・Run #210復旧

確認時点：release HEAD bdc7a4ba4003af7e15f057553542833cad9a23e4、main 3a3fd07ccda20582dadee103070f5ea7ee392de1、PR #5 open/mergeable、authoring HEAD 740d613ffe9191dedf442824a052c123c827d8f3。Run #209/#210は限定Quarto・HTML成功後、check_browser.py L837の AssertionError([15,15,15,15]) で失敗。L544の図5.6絶対誤差配列がブラウザー例外リスト errors を上書きした。真の例外有無は再検証。#210ログでは第1〜4章2画面合格、45解答×2画面開閉、図5.6 4組DOM数値照合、図5.4の可視式・曲線・操作検査を通過後に最終assert失敗。Run #12 fixtureの成功は別証拠として保存。全56章回帰は未実施。

復旧変更：page_errors/absolute_errorsを分離、DOM/例外/console/request失敗保存、限定/全体の証拠ディレクトリ分離。図5.4は実QMDの安定アンカーで表示・保持を検査し、独自TeXパーサーをCIから除外。数学的レビュー：誤差(t,t,9-2t)よりMAE=9/3=3、RMSE=sqrt((2t²+(9-2t)²)/3)、定義域0≤t≤3。承認式の意味を維持、動的数値と曲線の独立検算も維持。全44項目の部分証拠を更新し、未完了を合格扱いしない。Work/Codex不使用。新コミットの限定・全回帰CI結果を確認するまでマージ不可。記録のみの更新はauthoringブランチへ。Track A・Part XI/XII・移設計画を保持。


## Run #211 限定技術検証成功（2026-12-09）

- 教材・検査コミット: 4fe9449d3363e26c9cb936ea7d950fe6041cf092。PR #5 open、mergeable、main 3a3fd07ccda20582dadee103070f5ea7ee392de1。
- Run #211 (48299947987), build job 148289256540: unit tests、JS構文、掲載Python、限定Quarto、生成HTML、PC/mobile限定ブラウザー検査の各stepは success。全56章renderは実行中。全体HTML・browser・artifact保存は未確認。
- 実行中jobのログ取得は404 BlobNotFound、artifact一覧は空。限定成功はstep結果に基づく。個別ログ・スクリーンショット・全章回帰を取得するまで最終受入44件・マージ・公開は未完了。
- 既存#210/#12証拠を保持。#211では安定数式アンカー、数値・曲線・操作、uncaught JavaScript例外のゲートが有効。独立学術レビュー・目視は別途必要。
- 記録のみの更新はauthoringブランチに保存し、PR #5のCIを再起動させない。次は同一SHAのRun #211完了確認、ログ・artifact照合、条件を満たした場合にmain統合・Pages検証。Work/Codex不使用。
