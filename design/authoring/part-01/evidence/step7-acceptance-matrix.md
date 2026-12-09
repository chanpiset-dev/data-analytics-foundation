# Phase B Step 7 — 全44項目の受入記録

対象原稿：v0.3.1（`chapter-01.md`〜`chapter-05.md`）。基準レビュー：Step 5–6統合レビュー（U01–U32、I01–I12）。

状態は実装と受入検証を区別する。従来のunit tests 16/16、掲載Pythonセル17/17、図5.6の独立MAE/MAPE再計算4/4、JavaScript構文検査、git diff --checkの証拠を保持する。復旧後のブラウザー検査は安定アンカーで実表示・保持を、独立計算で数値・曲線・操作を検証する。数学的意味は独立レビューで確認。Run #12（診断fixture、ID 48254040331、artifact 16259494764）は1440px/390pxのfixtureにおける数式表示、初期/中間/最大値、曲線、スライダー、Play/Pause/Resetの成功証拠として保持するが、実教材ページの受入証拠とは区別する。Run #209（ID 48278636352）・#210（ID 48279190279）は限定render/HTML成功後、図5.6の絶対誤差配列による例外記録変数の上書きで最終assert失敗。第1〜4章PC/mobile 8/8、45解答×2画面幅、図5.6の4組数値照合、図5.4操作検査到達をログから独立確認した。全56章回帰未実施。全44項目は受入未完了として管理する。

| ID | 対象 | 実際に行った修正 | 対応ファイル | 受入検証・証拠 | 状態 |
|---|---|---|---|---|---|
| U01 | 章タイトル／目次 | QMDの章タイトルから手動の「第n章」を除去し、Quarto章番号に統一。 | `5章QMD、tests/test_source_math.py` | unit test + rendered heading check （追記：限定HTML成功（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U02 | 節番号・階層・アンカー | 見出しから手動節番号を外し、既存の章URLと明示アンカーを保持。図ラベルをQuarto参照へ統一。 | `5章QMD、tests/check_rendered.py` | rendered heading/anchor/link checks （追記：限定HTML成功、1〜4章リンクPC/mobile成功（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U03 | 図1.3の縦軸 | 図1.3の不要なグラフを廃止し、平均・範囲・分散を比較する表に置換。 | `book/01-analysis.qmd` | source test: replacement table and no old plot slot （追記：単体テスト・限定HTML成功（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U04 | 凡例・余白 | SVG内固定凡例をHTML凡例へ移し、折返しと図別サイズを設定。 | `assets/part-i-figures.js, assets/style.css` | PC/mobile screenshot and overflow check （追記：1〜4章PC/mobileブラウザー成功。第5章最終表示・目視未確認） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U05 | 定義・命題の枠 | 定義・命題を意味に応じたcalloutに整理。 | `5章QMD` | rendered callout role/style check （追記：5章×2画面のcallout役割・色検査通過（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U06 | 証明の折り畳み | 原稿にある証明を全文保持したまま個別の折り畳みcalloutに格納。 | `5章QMD, tests/check_rendered.py` | source proof-count match + browser open/close （追記：原稿証明数照合・callout操作検査到達（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U07 | 図キャプション | 各図に内容を示す固有キャプションを付し、汎用の定型文を除去。 | `5章QMD` | source uniqueness + rendered caption count （追記：限定HTML、図キャプション検査到達（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U08 | 観測列の数学表記 | データを順序と重複値を保つタプル・列記法で記載。 | `01-analysis.qmd, 04-population.qmd` | source notation review + math render （追記：限定数式描画検査到達。数学表記レビュー未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U09 | 図1.3の要否 | 図を削除して比較表へ置換し、旧fig-ch1-1-3アンカーを表前に維持。 | `01-analysis.qmd, tests/test_source_math.py` | anchor-preservation assertion + browser link check （追記：単体テスト・限定HTML成功（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U10 | 英語併記 | 標準略語・専門語の初出に必要な英語だけを残し、図ラベルを日本語へ統一。 | `5章QMD, assets/part-i-figures.js` | source/string audit + screenshots （追記：1〜4章スクリーンショット保存。目視未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U11 | 複数行数式 | 全aligned式の等号位置を点検し、各式行の最初の等号前に整列記号を配置。 | `02-question.qmd, 03-hypothesis.qmd, tests/test_source_math.py` | automated aligned-row source check + MathJax browser check （追記：単体・数式描画検査到達（#210）。組版目視未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U12 | 図2.2記号 | 成功を丸、失敗を×、平均を横線で示し、凡例・方式・秒の軸を一致。 | `assets/part-i-figures.js` | SVG structure/data and screenshot review （追記：第2章PC/mobile合格（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U13 | 図2.3選択点 | 重みスライダーが選択点と縦横ガイドを描画座標ごと更新する。 | `assets/part-i-figures.js, tests/check_browser.py` | browser data-coordinate assertions （追記：第2章PC/mobile合格（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U14 | 図2.3再生操作 | Play/Pause/Resetを追加し、Resetを初期重み5/6へ復帰。 | `assets/part-i-figures.js, tests/check_browser.py` | browser control and reset checks （追記：第2章PC/mobile合格（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U15 | 図2.5サイズ | 分析計画図だけ最大幅620pxに縮小。 | `assets/style.css` | computed width + desktop/mobile screenshots （追記：第2章PC/mobile合格。目視未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U16 | 図3.5サイズ | 検証フロー図の最大幅を920pxに拡大し、モバイルでは画面幅に追従。 | `assets/style.css` | computed width + desktop/mobile screenshots （追記：第3章PC/mobile合格。目視未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U17 | 冒頭の問い形式 | 第1〜5章は概念導入から始める構成にし、太字の孤立した問いを外す。 | `5章QMD, tests/test_source_math.py` | unit and rendered opening checks （追記：単体・限定HTML成功（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U18 | 抽出法比較 | 抽出方法を対象・利点・限界を示す表で比較。 | `04-population.qmd` | source/article correspondence + mobile table check （追記：第4章PC/mobile合格（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U19 | 図5.2の単位 | 絶対損失と二乗損失を共通横軸の別パネルとして表示。 | `assets/part-i-figures.js` | SVG panel labels/units + screenshots （追記：第5章数値/SVG検査到達（#210）。最終目視未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U20 | 連続曲線の点 | 線・点・棒を独立指定し、関数曲線から不要な点マーカーを排除。 | `assets/part-i-figures.js` | SVG node-type checks + browser screenshots （追記：第1〜4章PC/mobile合格、第5章図検査到達） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U21 | 指標の定義と解釈 | ME/MAE/MSE/RMSEの定義・意味・単位を表にし、MEの符号とMSE/RMSEの順位条件を本文に保持。 | `05-metrics.qmd` | source test + rendered table/math checks （追記：限定HTML・数式描画検査到達。数学レビュー未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U22 | 図5.3実績・予測 | 週次の実績・A・Bを同じ線・点規則で描き、誤差を週ごとの棒、整数週軸で表示。 | `assets/part-i-figures.js` | data-to-SVG geometry + screenshots （追記：第5章図5.3データ検査到達（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U23 | 図5.4操作 | tを0〜3、刻み0.1で操作し、Play/Pause/Resetと数値を連動。 | `assets/part-i-figures.js, tests/check_browser.py` | browser slider/control checks （追記：図5.4操作検査通過後に最終例外判定失敗（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U24 | 図5.4の必要性 | 図を残し、MAE=3固定時のRMSE対t連続曲線とA/B端点を描画。 | `assets/part-i-figures.js` | RMSE coordinates and endpoint checks （追記：図5.4全31曲線点・端点検査到達（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U25 | 図5.4数式表示 | 固定数式と動的数値を分離。数学的意味は独立レビュー、描画済み数式は安定アンカーによる実可視性、数値表示と曲線は独立計算で検査。MathJax内部タグや特定の分数コマンドには依存しない。 | book/05-metrics.qmd, assets/part-i-figures.js, tests/check_browser.py | Run #12 fixture: 1440px/390pxで表示・値・操作成功（artifact 16259494764）。Run #209/#210では実教材の式・可視性・操作検査を通過したが、最終例外判定で失敗。修正後再確認が必要。 （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 診断fixture・実教材部分証拠あり／最終受入待ち |
| U26 | 図5.5損失比較 | 絶対損失と二乗損失を別パネルにし、中央値3・平均5の最小点だけを強調。 | `assets/part-i-figures.js` | source data and SVG panel checks （追記：図5.5独立損失計算検査到達（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U27 | 図5.6商品比較 | 商品S/L別の方式A/B並列棒をMAE・MAPE別パネルに再設計。元の8行データから値を計算。 | `assets/part-i-figures.js, tests/check_browser.py, tests/check_part_i_python.py` | independent MAE/MAPE and DOM metric comparison （追記：図5.6四組のMAE/MAPE DOM照合成功（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U28 | 文章の情報密度 | 重複説明を整理しつつ定義・仮定・証明・例・限界を保持。QMDは承認本文範囲から作成。 | `5章QMD, tests/test_source_math.py` | approved heading/proof-count and content-diff review （追記：承認原稿見出し・証明数照合成功。本文レビュー未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U29 | 全図番号・相互参照 | 図ラベルと本文@参照を一対一にし、Quarto自動採番に統一。削除図1.3は表に旧アンカーを保持。 | `5章QMD, tests/check_rendered.py` | source label/ref set + rendered ID/link checks （追記：限定HTML、図参照検査到達（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U30 | 等号の整列位置 | 第2章の例をp_A&=p_B=3/4とし、全aligned行を静的検査。 | `02-question.qmd, 03-hypothesis.qmd, tests/test_source_math.py` | automated source assertion + MathJax browser layout （追記：単体・数式描画検査到達。等号位置目視未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U31 | 5.1の導入順 | 一般的必要性→評価指標の定義→検索と需要予測の例に順序を改訂。 | `05-metrics.qmd, tests/test_source_math.py` | ordered source assertion + rendered first-section check （追記：単体・限定HTML成功（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| U32 | 章見出し・概念順 | 第1〜5章の冒頭と節見出しを概念の導入順に統一し、未導入概念の「役割」から始めない。 | `5章QMD, tests/test_source_math.py` | approved heading sequence and rendered opening checks （追記：承認見出し列照合成功（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I01 | 図1.1曲線と観測 | 連続曲線は線のみ、正午2点は独立した観測マーカーに分離。 | `assets/part-i-figures.js` | SVG line/circle counts, coordinate and screenshots （追記：第1章PC/mobile合格（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I02 | 2.3/3.4/4.5連動 | 値の変更に合わせ選択点・補助線・表示値を同時更新。 | `assets/part-i-figures.js, tests/check_browser.py` | browser output and exact coordinate assertions （追記：第2〜4章PC/mobile合格（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I03 | 5.6元データ再計算 | S/L・A/Bを元配列からMAE/MAPE算出し、画面data-metricsと独立計算を比較。 | `assets/part-i-figures.js, tests/check_browser.py, tests/check_part_i_python.py` | 4組の独立再計算 + live DOM match （追記：独立4組再計算・実教材DOM一致（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I04 | 棒の接続線 | 棒描画を系列ごとに独立指定し、棒を折線で結ばない。 | `assets/part-i-figures.js` | SVG path/rect counts + figures 3.2/5.3/5.6 checks （追記：第1〜4章PC/mobile合格、第5章図検査到達） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I05 | 系列の描画種別 | line/marker/barを別々に指定し、基準線は端点マーカーなし。 | `assets/part-i-figures.js` | SVG geometry tests + browser inspection （追記：第1〜4章PC/mobile合格、第5章図検査到達） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I06 | 凡例の重なり | 凡例をHTML flex要素へ移し、折返し・色と記号の識別を実装。 | `assets/part-i-figures.js, assets/style.css` | desktop/mobile legend bounds and screenshots （追記：凡例境界検査到達。目視未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I07 | 軸目盛り | 離散データは整数・カテゴリ、連続軸は読みやすい指定目盛りへ変更。 | `assets/part-i-figures.js` | tick source assertions + screenshot review （追記：第1〜4章PC/mobile合格。目盛りの目視未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I08 | Python出力の単位 | 17セルの出力に指標名・単位・丸めを付け、全セルを独立実行。 | `5章QMD, tests/check_part_i_python.py` | 17/17 independent Python cells and captured stdout （追記：17/17掲載Pythonセル実行成功（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I09 | 図固有キャプション | 各図の説明を個別化し、図枠ラベル・キャプションを同数に。 | `5章QMD, tests/test_source_math.py` | uniqueness/count and rendered caption check （追記：限定HTML・キャプション検査到達（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I10 | 図4.2重複所属 | 固定・無作為の両方に属する値を「重複」として明示。Resample/Resetを実装。 | `assets/part-i-figures.js, tests/check_browser.py` | initial overlap, changed sample and seeded reset browser checks （追記：第4章PC/mobile合格（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I11 | 図3.1/4.3データ・重み | 図3.1/3.2は承認本文の対応損失・改善値を使用。図4.3はA/Bの記録数・記録重みと生徒重みを表示。 | `assets/part-i-figures.js, 03-hypothesis.qmd, 04-population.qmd` | source tables vs SVG coords and labels （追記：第3・4章PC/mobile合格（#210）） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |
| I12 | フローチャート領域 | 縦方向に配置し、ノードと矢印をSVG viewBox内に収める。2.5/3.5の個別幅を設定。 | `assets/part-i-figures.js, assets/style.css` | SVG bounds/labels and desktop/mobile screenshots （追記：第1〜4章PC/mobile合格。図の目視未完） （#211：限定10/10成功。全体回帰失敗、最新修正の再検証・目視／学術受入待ち） | 部分証拠あり／最終受入待ち |


## Run #211 完了・回帰修正（2026-12-09）

- Run #211 (48299947987), commit 4fe9449d3363e26c9cb936ea7d950fe6041cf092, job 148289256540, artifact 16285247993（104341781 bytes）。限定10/10、全56章Quarto・HTML成功。全体ブラウザー72/114合格、42/114失敗（第6〜26章×2画面）。全42件は「解答・解説：」セレクターが従来形式「解答・解説」の2件を除外したため、期待7に対し5件取得。mainの成功時はコロンなしも対象。期待数・開閉検証を維持し、両形式を認識。fixtureに旧形式を追加し、56章のソースタイトル件数・番号を固定検査。
- 限定10ページで未捕捉例外・console・通信エラー0、45解答×2画面、図5.4は実教材の式表示・初期/中間/最大/Reset・Play/Pause成功。図5.6独立数値照合も成功。Run #12/#210の証拠を保持。
- 独立証明レビュー12件（authoring 5d57ad3）を保持。第3章標本平均の分散の証明で最終2行のLaTeX改行を追加し、回帰テストを追加。図4.2 PCログに数値1/3と重複ラベルの2件の重なりがあるため、重複セル内の2行の縦間隔を拡張。数学・データ・操作仕様は不変。
- 新しい技術コミットの限定/全回帰成功まではマージ不可。目視・学術受入は独立管理。Work/Codex不使用、Track A・Part XI/XII・移設計画維持。
