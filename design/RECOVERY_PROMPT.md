# 新しいチャットへの引き継ぎプロンプト

以下を新規ChatGPTチャットに貼り付けて作業を再開してください。

---

GitHubリポジトリ https://github.com/chanpiset-dev/data-analytics-foundation の main を確認し、Data Analytics Foundation（データ分析の原理と実践）の開発を継続してください。まず最新コミット・CI・公開ページ・design/以下のレビュー記録を取得し、事実を確認してから編集してください。公開URL: https://chanpiset-dev.github.io/data-analytics-foundation/ 。Quarto book、GitHub Actions/Pages、Python生成図、JavaScript/SVG操作図を利用しています。Codexは使用しません。

現在の対象はPart I〜IIIの既存19章。新規章は追加しない。完成基準は9〜10点だが、根拠なく完成と判定しない。初学者が独学できる自己完結型の教科書を目指す。文章量は制限せず、導入・動機・直観・記号・仮定・定義・定理・証明・例・解釈・限界を自然につなぐ。主要数式は独立した $$ ブロックまたは aligned 環境を使い、段落・箇条書きと整合させる。各概念の説明直後に教育的な補助図を配置し、不要な棒グラフは追加しない。整数の軸は整数目盛り、幾何学図は等縮尺、表と図は適切な幅、フロー図は原則縦方向。仮説検定の帰無分布・棄却域・p値・検出力、距離の幾何、固有ベクトル・SVD・微分・積分を重点的に確認する。Python実践は通常のコードとビルド時実行結果を維持し、必要に応じて複数例を追加する。ブラウザPythonは不要。操作図はJavaScriptで実装し、見出しに「インタラクティブ」と明記しない。時間依存の図にはPlay/Pause/Reset。確認問題には対応する折り畳み解答を付ける。

最新の既知の失敗: Run #26 (47386446559) のHTML検査で第9章の一重ドル区切りを検出。修正用コミット004b0e21ae617ad45dcfabcd016d73d63c84d387を引き継いだ復旧変更がmainにあるか確認する。GitツリーSHAをファイル取得refとして使わない。JS文字列のreplaceで $$ が $ に変換されないようコールバックを使う。品質検査を無効化しない。Python単体テスト、JS構文検査、Quarto render、HTML構造検査、デプロイ、実ブラウザPC・モバイル操作検証は別々に記録する。最新CIの失敗時はログを読み、原因を修正する。未確認を成功と書かない。全19章の数式組版の文章としての自然さ、証明の厳密性、補助図の不足、操作図の境界条件、演習の整合性を引き続き点検する。元の社内教材・非公開データは公開リポジトリに転載しない。

報告は簡潔に。過剰な段取りを避け、修正は実際にGitHubに反映し、変更・検証結果・残課題を明記する。毎回クリック可能なNext Stepと任意の追加要望欄を付ける。引き継ぎ文書も必要に応じて更新する。

## 参考資料と最新の確認事項

Run #27 (47387794132) はビルド、HTML品質検査、デプロイすべて成功を確認。Sothea Has氏の公開講義一覧 https://hassothea.github.io/talks/ と Frequentist vs Bayesian Statistics https://hassothea.github.io/files/teaching/MAC/Freq_Bayes_Stat.html を教育構成の参考とする。HTML本文を確認済みだが埋め込み図の実動作は未確認。原文・画像・コードを転載しない。独自の例、証明、図を用い、出典を明記。第17・19章を共通の正答率の例で接続する改訂を実施。全19章の全面改訂・実ブラウザ検証は未完了。

## Option C — 概念図追加

全19章の導入・概念説明に独自のSVG模式図を追加（22図）。第17〜19章は各2図。既存のPython図、操作図、演習、数式を維持する。HTML検査に全章の模式図の存在確認を追加。新規章なし、Codex不使用。今回のCI・公開結果と実ブラウザでの全図目視検証は別途確認する。次工程では概念と図の整合、図の密度、モバイルの文字サイズ、数学的厳密性を独立評価する。完成基準9〜10点への到達は未認定。

## Option C 追加改訂

Run #29 (47461134540) はビルド・HTML検査・公開成功を確認。各章にさらに1点ずつ、既存の概念説明に対応した独自SVGを追加（計41点の概念SVG）。既存のPython・演習・操作図は維持。最新CIの確認と実ブラウザの目視点検、独立した完成品質評価が残る。

## 可視化品質改訂

Run #30 (47462252457) のビルド、HTML検査、デプロイ成功を確認。全19章の41点の概念SVGのラベル・キャプションと既存Python図の主要描画命令を確認。確率棒の尺度、標準化の定義、正規区間の仮定、独立標本の共通分散、ベイズ事後予測の条件付き独立性を明確化。SVG title、重複ID・XML構造・キャプションの検査を追加。実ブラウザでの全図・操作検証と既存Python図の全面的な数値検証は未完了。完成評価未認定。

## 教育的な図の読み方の改訂

Run #31 (47463514715) のビルド・デプロイ成功を確認。全19章41点の概念図に、概念固有の短い見出しと読み方を追加し、共通デザインを整えた。図の位置と読み方の整合を原稿で確認し、HTML構造検査に読み方・見出しを追加。図の新規追加・既存科学図の全面改修は今回実施していない。最新CIと実ブラウザ表示の確認、独立品質評価は残る。

## 科学的可視化の再設計

Run #32 (47464220075) のビルド・HTML検査・公開成功を確認。全19章で各1点、計19点の既存SVG本体を再設計。全41図を維持。座標軸・共通尺度、重み、方向、条件付き確率の有限標本空間、標本平均の厳密な確率質量、正規検定の尾部、ベータ事後分布の形状を明示。既存Python・JS図の全面改修と実ブラウザ目視検証は未完了。最新CI・公開を別途確認する。完成評価未認定。

## 科学的可視化の再設計・第2弾

Run #33 (47464730022) 成功確認。残り22点の概念SVGの本体を再設計し、全41点の二段階改訂を実施。全19章のPythonセルを原稿で点検し、14章分の描画処理を改修（重み付き変化率、混同行列の尺度、SVDの数値ラベル、等高線、符号付き反復誤差、CDF、ヒストグラム面積、信頼区間、検定尾部等）。最新CI・実ブラウザ目視検証・操作図の動作確認は未完了。完成評価は未認定。

## 操作図の改訂

Run #34 (47465572291) の成功確認。既存共通操作図8種を確認し、射影の原点軸、二項分布の端点、勾配法の符号付き偏差、事前分布の選択、微分のPlay/Pause/Resetを改修。実ブラウザ操作と最新CIは未確認。今後は実装・修正のたびに必ず本ファイルを更新し、最新コミット・検証結果・残課題を区別する。GitHub連携を直接呼び出し、通常Webアクセスの失敗と混同しない。完成評価未認定。

## 全19章共通品質基準（2026-12-05）

Run #35 (47467287910) 成功確認。全19章の独立数式を点検し、数式直後に孤立する日本語句読点を数式内のピリオド・コンマへ移動。日本語本文は維持。分数は \\frac、複数行の導出は aligned を優先。第10・13・15・16章に厳密な折り畳み証明を整備。共通操作図8種類すべてにPlay/Pause/Resetを設け、手動操作は維持。パラメータ掃引は時間発展や逐次観測と区別する。HTML検査に孤立句読点と証明表示の確認を追加。今回のCI・デプロイ・実ブラウザ操作は未確認。実装ごとに本ファイルを更新すること。完成評価未認定。

## 全19章の数学的厳密性改訂

Run #36 (47468956429) 成功確認。全19章の主要定義・数学的基礎を点検し、各章に1件、計19件の折り畳み証明・導出を追加。特にSVDの最良近似、凸制約下の最適性、確率収束から分布収束、p値の一様性、Beta事後平均を補強。既存図・操作・Python・演習を維持。全定理の完全な証明監査は未完了。最新CI・公開・実ブラウザ動作は別途確認する。完成評価未認定。

## 証明表示の修復

Run #37 (47469903853) はCI成功だが、ユーザーの実画面で第16章のcallout構文漏れとインライン数式欠落を確認。全19章の証明ブロックを関連する説明・定理の後へ移動し、空行とドル区切りを統一。第12章のBayes公式は先に明示し、第16章の確率収束⇒分布収束は事象の包含、不等式、liminf/limsup、連続点の極限まで明示した完全な導出に改訂。検査は各証明タイトルと対応する折り畳み制御を確認し、生のcallout構文漏れを検出する。今後は定義→定理→証明→解釈の順序と、チャットで提示した証明と実装の一致を確認する。最新CIおよびブラウザ再確認は未完了。

## 全章の表示品質・Pythonコード折り畳み

Run #38 (47471214846) はbuildとHTML検査の成功を確認し、deployは確認時点で実行中。全19章の23件の折り畳み証明の配置・構文を原稿で確認。Pythonコードは全セルを初期状態で折り畳み、実行結果と図を常時表示する。Quartoの共通設定 code-fold: true と code-summary を使用し、セルごとの例外設定は設けない。HTML検査で各Pythonコードが閉じたdetailsに属することを確認する。証明の各calloutと数式を個別検査する既存基準を維持する。最新CI・公開ブラウザ確認は別途行う。

## 教育的説明の改訂

Run #39 (47471438297) のCI・HTML検査・デプロイ成功を確認。全19章の導入に章固有の問いと動機、数学的説明の入口に既存例と接続する具体的な数値・解釈、章末に次章への橋渡しを追加した。第3章で観測差と確率変数の区別、第10章で初期値が最小点の例外、第16章の標準誤差問題で公平な独立コイン試行の条件を明示。既存の証明、図、Python実行、折り畳み、操作図を維持。今回の改訂は教育的導入・橋渡し中心で、全節の独立した教育効果評価や重複削減、実ブラウザ検証は未完了。最新CI・公開結果は別途確認する。完成評価未認定。


## 独立総合品質レビュー（2026-12-05）

評価対象 5ac09476c665da6581d113e0a72ce4a1b5685926、Run #40 (47472053039) 成功。全19章の原稿、証明、演習、Pythonセル、共通JS・CSS・HTML検査を確認。実ブラウザ・全図目視・数値テストの独立再実行は未確認。教材コードは変更しない。8項目等重みの暫定評価は7.09/10、完成未認定。項目順は数学・教育・証明・図・Python・演習・デザイン・操作性。

|章|8項目の点数|平均|
|---|---|---:|
|1|8 / 8 / 7 / 7 / 7 / 7 / 7 / 7|7.250|
|2|8 / 8 / 7 / 7 / 7 / 7 / 7 / 7|7.250|
|3|7 / 7 / 8 / 7 / 6 / 5 / 7 / 7|6.750|
|4|8 / 8 / 8 / 7 / 6 / 5 / 7 / 7|7.000|
|5|8 / 8 / 8 / 8 / 7 / 6 / 7 / 7|7.375|
|6|8 / 7 / 8 / 6 / 7 / 6 / 7 / 7|7.000|
|7|8 / 8 / 8 / 8 / 7 / 5 / 7 / 7|7.250|
|8|8 / 7 / 7 / 8 / 8 / 6 / 7 / 6|7.125|
|9|8 / 8 / 7 / 8 / 7 / 5 / 7 / 7|7.125|
|10|8 / 8 / 8 / 7 / 7 / 5 / 7 / 7|7.125|
|11|8 / 7 / 8 / 8 / 7 / 5 / 7 / 6|7.000|
|12|8 / 8 / 8 / 8 / 6 / 5 / 7 / 6|7.000|
|13|8 / 8 / 8 / 7 / 7 / 5 / 7 / 7|7.125|
|14|8 / 8 / 8 / 8 / 7 / 5 / 7 / 6|7.125|
|15|8 / 8 / 8 / 8 / 7 / 5 / 7 / 6|7.125|
|16|8 / 8 / 8 / 7 / 7 / 5 / 7 / 6|7.000|
|17|8 / 8 / 8 / 7 / 7 / 5 / 7 / 6|7.000|
|18|7 / 8 / 7 / 8 / 8 / 5 / 7 / 6|7.000|
|19|8 / 8 / 8 / 7 / 7 / 5 / 7 / 7|7.125|
優先順位：P0 数学・図の明白な不整合を修正（第1章観測SVGの時刻説明と母分散表記、第3章確率変数/実現値の混在、第7章射影の例・設問対象の明記、第18章FWER設問の個別有意水準と一様p値条件、両側検定と閉区間の境界規約、第13章二項演習の独立・同一確率条件）。第4章の人A/B重み図のグループ配置も確認。P1 全章で基礎・導出・応用・誤解訂正・Python実践の段階別演習を増やし、詳細な折り畳み解答を追加。第3・4章の分析ケース、第8章のFrobeniusノルム導入とSVD証明の補足、第9章の偏微分のみ存在する反例、第11章のエントロピー・距離の区別、第16章のCLT標本サイズ変更、第17章の反復被覆と既存MLE証明の折り畳み、第18章のp値/有意水準/検出力の操作、第19章の逐次更新と予測依存を重点化。P2 Pythonセルの依存関係・数値assert・入力と出力の読み方、章内重複削減、図を関連説明へ配置、証明を定理後へ配置。P3 Playwright等の実ブラウザCIでMathJax、各callout、各コードfold、SVG境界、全Play/Pause/ResetとPC・モバイル幅を確認。現在のHTML検査は構造検査であり意味や動作の完全保証ではない。実際の教材コード変更なし。次工程はP0/P1を優先し、完成度9〜10の再評価は修正と検証後に行う。

## P0・P1改善（2026-12-05）

Run #41 (47475243122) 成功確認。全19章に基礎・計算・証明/導出・応用・Python実践を各1問、計95問と個別折り畳み解答、19件のビルド時実行例を追加。各章の数値例・assertを用意。第1章の観測図、第3章の確率変数表記、第4章の人別ラベル、第7章の射影例、第13章の二項分布の仮定、第18章のFWERと端点規約を修正。第8章のFrobeniusノルム、第9章の偏微分反例、第17章のMLE証明折り畳みを補強。第6章のベン図は円の交点・円弧方向を計算して確認（既存形状を維持）。HTML検査に各章5問の個別解答折り畳み確認を追加。P1のCLT・反復被覆・ベイズ更新はPython演習で補強したが、新規JS操作図・実ブラウザ検証は未実施。今回のCI・HTML検査・デプロイ結果は未確認。完成評価は再監査まで未認定。

## 自己完結型教科書・社内研修資料への品質基準変更

Run #42 (47476404538) の成功を確認。ユーザーの第11・15・16章等の公開画面の指摘を受け、ページ長・文章量を制約としない。全19章で異なる概念・事実・主張を段落や小節に分け、動機→定義（記号、仮定、公理を数式で明示）→定理・命題（独立した明示的なボックス）→折り畳み証明→解釈→具体例（目的、設定、計算手順、結果、解釈）→図・実践の流れを内容に応じて整える。関連しない概念を一段落で連結しない。図は必要な概念ごとに補い、ベクトル・比較対象を色、線種、端点、直接ラベルで区別する。第11章は距離の全公理、各距離、コサイン類似度、エントロピーの導入を分離し、具体的計算を充実。第15章は中心・広がり・箱ひげ図、第16章は弱大数の法則の仮定・結論を明示すること。既存のPython折り畳み、操作図、数式組版、演習・証明の基準を維持する。今回の変更は品質基準の記録のみで、教材本文の再構成は次工程。完成未認定。


## 本格教科書化・ロードマップ（2026-12-05）

復旧コミット 6ed68124cc70dbcb45d474f2ab7b5f027da81460 から第11・15・16章の改訂を引き継ぐ。新概念ごとに具体例と補助図を配置する。トップページに全19章のMermaid依存関係図、目的別読書順序、章リンクを追加。残り16章の本格改訂、全概念の図と例の対応監査、全証明の完全性、最新CI・HTML・デプロイ・実ブラウザ確認は未完了。完成未認定。


## Batch 1 本文補強

第1〜5章に測定尺度、判断規則、全称命題と平均改善、抽出枠、誤差指標の具体的な定義・比較例を追加。第3章に命題と折り畳み証明、第4章に抽出枠のMermaid図を追加。既存教材は維持。全概念の補助図・例の網羅性と残り11章の本格改訂は未完了。Run #44は確認時点でQuarto render中。最新CI・HTML・公開確認は未完了。


## 数学組版と説明の改善

Run #45 (47478364476) 成功確認。第3〜19章のPython確認節に目的と期待結果を追加。残り11章の具体例節を計算・解釈付きに改訂。第3〜5章の分析への接続を展開。Mermaid中央配置CSSを追加。全章の数学的数値列・分数・変数はLaTeXで記述し、数式直後の句点はピリオドを用いるという基準を追加。全本文の組版監査、全概念の補助図・定理証明の網羅性、実ブラウザ確認は未完了。完成未認定。


## 全19章の数学組版パス

Run #46 (47483006633) 成功確認。全19章の本文に数値列・分数・数値・一部変数のLaTeX変換を実施。既存コードフェンスを保持。第5章の具体例を途中式と解釈付きに展開。自動変換は複合式・変数・HTML・句読点の完全な意味的監査ではないため、全章の目視レビューと最新CI・公開確認を残す。完成未認定。


## 公開画面の指摘対応

Run #47のrender・HTML検査・deploy成功確認。ロードマップを3図に分割し明色指定、Mermaidコンテナ中央配置を強化。第6章の写像図ラベル日本語化、第9章の二次関数左端リーマン和・分割数操作・再生停止リセットを追加、第14章のY=X²をLaTeX化。全章精密監査、日本語フォントのCI実表示、最新CIとブラウザ動作は未確認。完成未認定。


## 日本語フォント修正

公開画面で Noto Sans CJK JP 未導入とグリフ警告を確認。CIに fonts-noto-cjk の導入、Matplotlibのフォント解決検査、HTMLへのフォント警告混入を拒否する検査を追加。最新CI・実表示および全19章精密監査は未完了。


## 日本語ラベル・組版監査

Run #49 (47485804933) の日本語フォント導入、レンダリング、HTML検査、デプロイの成功を確認。全19章のソースから英語の固定Matplotlibラベルと未変換数式候補を抽出し、固定ラベルの日本語化と第9・14章の数式修正を実施。動的ラベル、SVG、JS、複合式の全件意味監査と実ブラウザ確認は残る。完成未認定。


## 実ブラウザ品質ゲート

全19章とトップページをChromiumの1440px・390pxで検査するPlaywrightスクリプトを追加。MathJax、画像、フォント警告、Mermaid、コード折り畳み、主要操作図の再生・停止・リセット、横溢れ、JS例外を検査し、結果JSONと失敗時スクリーンショットをCI成果物に保存。公開前の必須ゲートとする。動的軸ラベル日本語化と狭幅CSSを補強。Run #50は確認時点でrender中。新規ブラウザ検査の実行結果、公開サイト実機、数学的内容の完成度は未確認。


## 統合監査：Run #51

40ケース中26合格、14失敗。失敗はトップと第1〜4・12・13章の両幅でMermaid子SVG待機タイムアウト。Quartoの出力構造を考慮し、ソースの図数と可視SVG数を照合する検査に変更（原因がセレクタだけかは再実行で検証）。SVG寸法・ラベル・構文エラーも検査。第14章の無相関と独立の反例を表・途中式・条件付き確率・解釈付きに展開。最新CI、デプロイ、全章の数学的教育的監査は未完了。

Run #52は第14章の追加数式の単独ドル区切りを単体テストが検出し停止。区切りを修正し再検証する。


## 統合監査継続

Run #53は確認時点で実行中。第6章の単射・全射・全単射の定義と逆写像の命題・証明、第9章の破損した差分商、第17章の推定量MSEの定義・定理と信頼区間演習、第18章の片側検定演習を修正。全章監査とブラウザ全件合格は未認定。


## ブラウザ合格と演習監査

Run #53・#54の単体テスト、HTML、Chromium全40ケース、Pages deploy成功を確認。残り15章の段階別演習の計算・証明と定義ボックスの有無を抽出して点検し、第1・2・4・5・7・10・11・16・19章の計算演習を組版・途中式・解釈の観点で修正。全概念・全証明・図の網羅的監査は未完了。今回のCIと公開は未確認。完成未認定。


## 概念監査追加
Run #55は確認時点で実行中。第7・10・14・19章の既存本文を確認し、内積・射影、凸性・局所最小、分散・共分散、Beta共役性の定義・定理・証明を明示した。全19章の概念網羅性・補助図監査は未完了。新規CI・公開未確認。


## 座標ラベルと概念監査

Run #55 (47488124475) 成功確認。全19章の節見出しと座標ラベル生成箇所を点検。第11章の tuple(z) を tuple(z.tolist()) に変更、ラベル位置を分離、日本語軸と3桁出力を追加。HTML出力のNumPy scalar repr検査を追加（画像内文字の直接検査ではない）。第12章の条件付き確率測度の定義・定理・可算加法性の証明を追加。全概念の精密監査と最新CI・画像目視は未完了。

Run #56 (47488565991) 成功確認。最新mainの第7・10・14・19章の変更を保持し、競合しない座標修正と条件付き確率の改訂を統合。新CI未確認。

第8章のSVD存在定理と残差の直交性の折り畳み証明、第13章の分布関数・質量・密度の定義と密度例、二項分布の定理を追加。Run #57は確認時点で実行中。全章概念監査・新CI・公開画像確認は未完了。


## Option A — 全19章の概念対応表と実際の本文改訂（2026-12-05）

基準コミット f6e7841f9681c4eb4775006dd45893d37732db27 を GitHub連携で確認。Run #57 (47489202660) と #58 (47489294094) はいずれも build・Python単体テスト・JavaScript構文・Quarto render・HTML品質検査・Chromiumブラウザ検査（20ページ×1440px/390px）・Pages deploy が成功。これは旧コミットに対する証拠であり今回の修正の検証結果ではない。

第11章の座標コードが tuple(z.tolist()) に変わり、ラベル位置、日本語軸、3桁の出力がmainに存在することを確認。#58はそのソースを含むコミットのデプロイ成功。公開画像内の実文字列の目視確認は未完了（ブラウザ検査は画像破損を検出するが画像内ラベル文字を認識しない）。

全19章の見出し・定義・定理/命題・証明・実例・概念SVG・Pythonセル・解答ブロックを調査。章単位の概念対応表 design/concept-coverage-matrix.md を新規作成。今回の内容改訂は第5章（誤差指標の定義）、第9章（全微分可能性と連続性の定理・証明）、第16章（確率収束と分布収束の定義）、第18章（有意水準・p値・検出力の定義）、第19章（事前分布・尤度・事後分布の定義）。新章なし。主な既存図・Python・演習を保持。全概念の一対一対応・数値図の独立再計算・公開実機での全章目視は未完了。品質9〜10点の完成認定は行わない。

今回のコミット：a7286e85、7bdfac25、3032b788、5f1bad48、bb464060、d738490a、eb9cda46。新CIの実行結果を必ず改めて確認し、失敗時はログに基づき修復する。mainを強制更新しない。

## Run #66 復旧と継続監査

Run #66は第9章の単独ドル区切り2行により単体テスト失敗。5093817759a6f83b213e19fa2c64c8ae245ad23bで修正。全19章の単独ドル行がゼロであることを再取得して確認。第9章の連鎖律、第12章の排反と独立、第18章のBonferroni定理を補強（1fcd5616、d6dfa325、25fbf029）。概念対応表に継続記録を追加。新CI・HTML・ブラウザ・公開は未確認。全節の数学的精査、図の独立検証、完成認定は未完了。既存品質ゲートを維持する。

## 2026-12-05 優先5章の継続監査

Run #72は開始時pending。第8章SVD再構成と階数、第9章微積分の基本定理と短冊近似の数値チェック、第10章正定値二次関数の学習率条件、第11章L2/L∞三角不等式、第16章CLTの特性関数による導出を追加。スペクトル定理・Lévy連続性定理・強大数の法則の一般証明は未収録。残り14章の精密監査、図の全座標検証、最新CI・HTML・ブラウザ・公開確認は未完了。品質ゲートは変更しない。完成認定なし。

## 2026-12-05 残り14章の補強

基準 Run #80 成功・ddb944068a0841d8427ae6a8ef35131a5f7a4821。対象章の概念構造を確認し、今回の変更章: book/01-analysis.qmd, book/02-question.qmd, book/03-hypothesis.qmd, book/04-population.qmd, book/05-metrics.qmd, book/06-sets.qmd, book/07-vectors.qmd, book/12-probability.qmd, book/13-distributions.qmd, book/14-moments.qmd, book/15-descriptive.qmd, book/17-estimation.qmd, book/18-testing.qmd, book/19-bayes.qmd。全図の座標検証・全節の独立精査は未完了。新CIと公開は未確認。品質ゲート維持、完成認定なし。

## 2026-12-05 可視化監査

Run #81 成功を確認。全19章のインラインSVGラベルと操作図の種類を確認。第10章の符号付き偏差の静的図を初期値0に整合、第17章の区間図の無意味な縦目盛を除去、第16章の固定経路を明示。ブラウザ検査に射影直交性・二項質量・初期偏差の数値検査を追加。全静的図の座標、Python生成図、公開ページ目視は未完了。新CI未確認、完成認定なし。

## 2026-12-05 Python図の監査（Run #82成功後）

全19章のPython描画セルとSVGラベルを取得。第7章座標軸と射影検算、第8章行列色尺度と残差検算、第9章割線共通点・単位勾配、第15章ヒストグラム横軸と面積検算、第18章臨界値を描画格子に含め独立検定条件を明示。実際の画像の目視、全SVG座標の独立検算、新CI・公開確認は未完了。完成認定なし。

## 2026-12-05 生成物監査

Run #83成功。Pages artifact 15922325780 を取得・展開し全61 PNGを縮小一覧で目視。第8章のカラーバー重なりと負のゼロ表示、第15章の棒上ラベル余白、第11章のノルム図凡例を改善。公開URL直接取得は失敗。全SVG座標・モバイル個別目視・新CIは未確認。完成認定なし。

## Run #84 生成物再監査

第8・11・15章の16画像一覧を目視し、カラーバー分離・単位球凡例・ヒストグラム余白を確認。第11章エントロピーの負のゼロ表示を修正。全19章の生成HTMLから静的SVG43個を抽出し、数値指定のテキストアンカーがviewBox内にあることを確認（文字全体の境界・数学的座標の完全検算ではない）。独立ChromiumはローカルHTTPがERR_BLOCKED_BY_ADMINISTRATORで失敗。新CI・公開・完成認定は未確認。

## Run #85 後の検証基盤改訂

正常時も20ページ×2幅の全ページPNGを保存する処理を追加。SVG文字の実測境界・描画領域外候補・文字矩形交差候補をJSONへ記録する。候補は意図的配置もあるため自動不合格にはしない。既存CI検査は維持。新CIの実行結果、画像の目視、全章の独立した数学・教育品質監査は未確認。完成認定なし。

## Run #86 実測SVG監査

CI成功、成果物15923861012に40 PNGとresults.json。文字矩形交差候補は第3・9・10・13章の両幅、領域外候補なし。4章の静的SVGラベル位置を修正。第9章の別SVGの2/x候補は未修正。全画像の個別目視、全章の独立数学・教育品質評価、新CIは未完了。完成認定なし。

## Run #87 本文監査

全19章のソースを取得し、1–3章の本文中心、4–19章の導入・定義定理証明見出し・Pythonセル数を確認。1章重複削減、2章失敗検索の時間定義と数値例、3章対応差の表とPythonの統一、18章第2種誤りの塗り境界を修正。4–19章の証明全文の独立検算、章別採点、Run #87画像再検査、最新CI・公開は未完了。完成認定なし。

## Batch Q2 — 定義・証明ブロック監査

Run #88成功を基準に6–11章のcallout-noteを精査。6章逆写像の逆命題・一意性、7章CS等号条件、8章SVD最良近似の重み下界、9章全微分の導入順序と連鎖律剰余、10章収束先、11章Jensen定義域とL1三角不等式を補強。本文全体・全Python・全図の独立検算、章別数値採点、新CI・公開確認は未完了。完成認定なし。

## Mermaid readability follow-up

CSS commit 163f7d271ad52ce150262ae8ffb85195cfb8eb75: desktop width cap 680px, mobile minimum 420px with scrolling. Run #90 succeeded; Run #91 (47502665325) was in progress at inspection, artifacts not yet available. Public URL retrieval failed. Verify actual Mermaid SVG dimensions, label sizes, aspect ratio and mobile overflow across all chapters, especially 1.5, 2.2, 2.3.2. Do not claim visual acceptance before inspecting rendered evidence.

## Mermaid Run #91 follow-up

Run #91 succeeded; artifact 15924969543 contains 40 screenshots and 13 Mermaid diagrams per viewport including index. Removed conflicting desktop height cap to preserve intrinsic ratio; added HTML label effective font-size and scroll geometry diagnostics. New CI and individual visual inspection remain pending. No visual acceptance claimed.

## Run #93 Mermaid geometry audit

Run #93 succeeded; artifact 15926395177. All 26 geometry records measured: desktop labels 12.5–49.5px, mobile 7.7–30.5px; mobile scroll 81px. Desktop tall diagrams 1421/1824/1011px. Use per-diagram width derived from intrinsic viewBox and computed label size, target 16px. Individual screenshot inspection and new CI remain pending.

## Run #94 individual Mermaid sizing

Artifact 15925864329 extracted successfully. All 26 geometry records show ~16px labels. Chapter 3 diagram 220×590 (previously 680×1824), chapter 1 classification 870×278, chapter 2 first 864×582; desktop column 749px. Set explicit per-page diagram widths, restore chapter 1 classification to 680px (user-approved earlier width), reduce chapter 3 to 185px, cap wide desktop diagrams at 740px. New rendered evidence and full individual visual inspection pending.

## Run #95 individual sizing verification

Run 47505384652 succeeded at fec8867a61eeeb3f89dfecd91b2c5a2b7fed3b0c. Browser artifact 15926259230, Pages artifact 15926716560. All 26 geometry records inspected: desktop scroll zero, label sizes 12.5–16.1px approximately; chapter 1 classification 680×217, chapter 3 flow 185×496, mobile scroll zero for chapter 3 and chapter 1 vertical flow. Screenshot crop sheets visually reviewed; some crops incomplete or misidentified, so full individual visual acceptance is pending. Mobile wide diagrams require up to 401px local scrolling; actual scroll interaction not tested. Public URL retrieval failed. Preserve current desktop sizing; prioritize complete element screenshots and mobile scroll usability before further changes.

## Mobile Mermaid and control labels

Preserve Run #95 desktop widths. Chapter 9 Riemann controls now Play/Pause/Reset, matching secant and shared labs; browser tests require exact English labels. Added per-diagram screenshots and scrollLeft round-trip checks, plus mobile-only scroll containment and centering. New CI and actual scroll/capture verification pending; no claim of completed mobile visual acceptance.

## Run #97 UI verification

Run 47506600932 at e6734d32fda6585293e0804580d2847a2c7d8eed succeeded including browser checks and Pages deployment. Browser artifact 15927022113 contains 40 passing page records and 26 complete Mermaid element screenshots. Both 13-diagram contact sheets visually inspected: no obvious clipping or overlap. Desktop widths preserved, zero horizontal overflow; chapter 1 classification 680×217 and chapter 3 flow 185×496. Mobile 10 scrollable diagrams reached their full scrollLeft extent (38–401px), three required no scrolling. Browser test uses exact Play/Pause/Reset selectors; CI passed. Physical touch gestures and independent live-site inspection not verified. No further CSS changes justified by this evidence. Preserve desktop sizing.

## Batch Q3 — targeted academic revision

Ch12: remove duplicate conditional measure proof; pairwise versus mutual independence counterexample. Ch13: induced distribution measure and equal-law distinct variables. Ch14: prove Markov/Chebyshev inequalities before their use in Ch16; repair exercise notation. Ch15: prove median absolute-loss minimization, distinguish nonunique minimizers and convention; correct random statistic notation. Ch16: counterexample to converse of probability-to-distribution convergence. Existing UI untouched. Source text review targeted; full SVG coordinate audit, execution, rendered review and CI pending. No final chapter acceptance or numeric quality rating claimed.

## Batch Q4 — targeted academic revision

Q3 Run #99 (47507762660), commit 5533ac05b36f3b2c4bbae88b18b67b1b1638eee9: build, rendered checks, browser checks and deployment succeeded. Ch17: consistency definition, MSE implication proof, unbiased inconsistent and biased consistent counterexamples, theoretical MSE plot; corrected interval color description. Ch18: finite-support p-value validity proof, discrete conservative example, composite-null supremum construction, exact enumeration. Ch19: beta-binomial predictive mass derivation and normalization, predictive variance, comparison plot with plug-in distribution and assertions, posterior mean under squared loss. Existing HTML and UI preserved. New Python execution, rendered SVG/HTML and independent public inspection pending. Targeted source review only, no final acceptance. Next: integrated academic and visual validation of all 19 chapters.

## Global Academic Audit — structural pass (not final acceptance)

Run #100 (47508350304) at 660c43eb654f884fa415ffc91b1b716a20bd00a9: unit tests, Quarto render, rendered checks, browser checks and deployment all succeeded. Reviewed headings and theorem inventory of chapters 1–18 and targeted source excerpts of 5, 11, 13, 19; not a full statement-level audit. Ch5: forward references and notation for expected asymmetric loss and Cauchy–Schwarz. Ch11 already introduces finite probability before formal probability. Ch13: move measurability definition to first section and align two-toss prose with existing figure. Ch15: link repeated median optimization to Ch5. Ch19: distinguish prior density from distribution and conditional independence. Existing raw HTML unchanged. Chapter-level structural assessment: 1–4 applied foundations present; 5 forward dependencies clarified; 6–10 mathematical definitions/proofs present; 11 finite probability preview present; 12 probability foundations present; 13 ordering corrected; 14–16 moment and limit theorem sequence present; 15 loss connection clarified; 17–18 inference proofs present; 19 Bayesian assumptions clarified. All chapters require full statement-level proof, exercise and figure audit before numerical acceptance. New commit CI pending.

## Deep Global Academic Audit — partial proof pass

Run #101 (47508999699) at eb599ca3001d0c42db044741f39bf78ca3f7d5b9 succeeded. Retrieved Ch1–11 source; output truncation prevented complete inspection of Ch2–4, and Ch6–11 inspection focused on definition/proof blocks (some truncated). Ch5 absolute integrability explicit; Ch7 projection residual orthogonal to direction even when projection is zero; Ch9 scalar derivative domain clarified; Ch11 mutual independence condition explicit. Ch12–19 not independently re-audited in this pass. No numerical chapter ratings: exercise, code, figure and full proof verification incomplete. Existing UI unchanged. Next: full source in individual chapter calls, statement-level evidence, then ratings. New CI pending.

## Deep audit — chapters 12–13
Run #102 (47509561426) at ee158de2cadb091d3ca66bf6e552d190eb1fefdd: success. Source review, not new runtime execution. See design/statement-audit-ledger.md. Chapters 14–19 pending. New CI pending.

## Pedagogical exposition audit — initial correction
User screenshot identified dense definitions, undefined terms, missing axiom separation and unexplained A/B. Ch12 reorganized sample points/events, sigma algebra, measure, probability axioms, proof and conditional example. Ch13 measurable mapping motivation, notation and counterexample added. Raw HTML/Mermaid unchanged. All other chapters require systematic first-use terminology, notation, assumptions, definition/theorem/proof layout and beginner exposition review. Ch14–19 statement audit still pending. New CI pending.

## Global exposition audit — initial Part II pass
Baseline 9869aec61bedb0a7a55b96a1d5a0aa7f021a5e39; Run #104 pending at initial check. Ch6–8 opening excerpts inspected, not full chapters. Ch6 set-operation table, example, domain/codomain/preimage; Ch7 separated inner product/norm/orthogonality with numerical example; Ch8 explains real vector spaces and scalar and specifies domain/codomain. Existing HTML and Python untouched. Other chapters and remaining sections pending; statement ledger statuses retained. Public URL direct access failed. New CI pending.

## Exposition audit — Ch14–16 partial pass
Run #104 success; #105 pending at check. Ch14 absolute integrability, second moments, centering, indicator and inequality assumptions separated. Ch15 quantile interpolation explicit with endpoint-safe formula and example. Ch16 iid/SE introduced, convergence definition moved before WLLN and separated. Source excerpts inspected; combined output truncated; no complete statement audit or fresh execution/visual acceptance. Ch1–5,9–11,17–19 and remaining sections pending. UI/code unchanged. New CI pending.

## Exercise audit — initial pass
All 19 chapter sources fetched and 95 numbered question prompts extracted; answers not exhaustively audited. Ch12 Q4/Q5 revised in 0737281e06e41447d6ba6f96a0d5cbd2d9237228. Ch1,2,3,7 Q5 revised with inputs, tasks, expected outputs, code inside answer; Ch7 Q2 direction clarified. Run107 success, Run108 in progress at check. Remaining exercises, 21 proof structures, fresh CI and visual checks pending.

## Semantic callout design
Definition/axiom blue ≔, theorem/proposition purple ∴, proof slate □; classify Japanese title prefixes on rendered Quarto callouts. Existing solution and warning styles, Mermaid sizing and collapse behavior untouched. CI and browser visual validation pending.

## Run 111 semantic callout regression
Run 111 succeeded; Pages artifact 15931706012 and browser evidence 15931815404 downloaded. Static HTML audit of all 19 chapters found 112 target titles (33 definitions, 22 theorems, 11 propositions, 46 proofs), all prefixed by hidden screen-reader text ノート. Original classifier reads textContent including that prefix, so misses them. Strip hidden labels from cloned title only, preserve accessibility. Add computed role/icon/background and collapse checks at both existing viewport widths. Local Chromium navigation blocked by administrator; new CI, visual review and public verification pending. Academic/exercise audits remain pending.

## Readability audit — partial worked-example pass
At 0f60249, Run 112 succeeded; Run 113 in progress. Fetched chapters 1–18, extracted exact 具体例 sections where present; chapter 19 and full paragraph review pending. Expanded worked examples in chapters 4,6,7,8,9,12 with explicit inputs, equations and interpretation. No new chapter or UI change. Fresh CI, rendered HTML, public visual review, remaining exercises and propositions pending. This is not a full academic acceptance.

## Integrated audit partial pass
Run 114 (e2ee7a5), 113 and 112 succeeded. Revised exact worked-example sections in chapters 3,10,16,17,18,19; revised Q5 prompts, answers and code placement in 10,16,17,18,19. Full paragraph-level review, other exercises and statement audit remain open. Fresh CI and visual evidence pending.

## Editorial preference — restrained textbook style
Remove all decorative callout icons (including native Quarto icon containers), retain semantic colors and collapse chevrons. Update browser assertions to check actual layout visibility, not only background image. Worked examples must state explicit questions, followed by a solution with aligned equations and natural prose; avoid excessive numbered step labels. Chapter 13.4 revised as reference. Apply to remaining chapters during integrated audit. Fresh CI and visual verification pending.

## Chapter 14 targeted exposition pass
Run 116 (6add829) succeeded. Chapter 14 full source retrieved; revised variance expansion proposition/proof/example, sum variance proof, correlation equality statement, Markov/Chebyshev derivations, worked-example question and Q2/Q5. Other paragraphs and exercises not certified. Artifact inspection and all-chapter example conversion remain pending.

## Worked example format batch 1
Chapters 3–7 exact worked-example sections revised to explicit questions and solutions; existing calculations retained. Run 117 is baseline; new CI pending. Remaining chapters and full paragraph, statement, exercise audits remain open.

## Worked example format batch 2
Chapters 8–12 exact worked-example sections converted to explicit questions and solutions, retaining equations. Chapter 11 clarifies zero-mass entropy convention; chapter 10 explicitly states limit. CI and rendered verification pending. Other sections not certified.

## Worked example format batch 3
Chapters 15–19 exact worked-example sections converted to explicit questions and solutions, retaining equations. All 15 previously pending exact sections now revised; chapters 13–14 previously revised. Chapters 1–2 and embedded examples, full paragraph/statement/exercise audits and independent collapse verification remain open. New CI pending.

## Embedded examples pass
Chapters 1–2: inspected embedded examples; revised temperature summary and search comparison questions/solutions, expanded affine variance derivation and store rate calculation, added explicit propositions before proofs. Full paragraph and exercise audit remains open. New CI pending.

## Run 121 recovery / chapter 10 focused audit
Run 121 failed test_chapter_delimiters: standalone single-dollar delimiters in chapter 10 limit display. Fixed both; no test weakening. Expanded convexity definitions, explicit first-order lower-bound theorem, exercise 3 self-contained statement and induction. Checked no standalone single-dollar line in revised chapter. New CI pending; all other paragraph/statement/exercise coverage and independent browser verification remain open.

## Focused chapters 6–7 exposition pass
Run 122 source unit tests passed; render/deploy not yet confirmed at inspection. Revised chapter 6 finite union cardinality proposition/proof, inverse bijection iff and notation, preimage definition and intersection proposition, exercise 3 elementwise proof; chapter 7 Cauchy–Schwarz theorem and equality definition, exercise 3 assumptions and derivation. Checked paired display delimiters and no standalone single-dollar lines in changed chapters. Python cells unchanged and not independently executed; remaining paragraphs/exercises and browser interaction verification open.

## Chapters 8–9 targeted pass
Runs 122 and 123 successful. Chapter 8: explicit Eckart–Young statement, Frobenius inner product, delta and singular-value definitions. Chapter 9: fundamental theorem and steepest ascent statements, chain rule aligned expansion, exercise 3 derivation and exercise 5 explicit inputs. Display delimiter parity checked. Python execution, independent browser interaction and remaining audit open.

## Chapters 12–13 exercise pass
Run 124 succeeded at 9490869; Pages artifact 15935985925. Chapter 12 Q2–3 explicit conditional probability calculations; chapter 13 Q2–3 expanded binomial calculations and normalization, Q5 explicit inputs and code inside solution. Delimiter parity checked. Full independent browser and Python execution, remaining chapters and paragraphs not certified.

## Exercise-first audit: chapter 11
All seven chapter 11 exercise prompts and solutions revised, including confirmation and advanced problems, Q1–5. Q5 code and output nested in solution, code-fold true; explicit inputs and expected values. Display delimiters checked. Remaining 126 exercises require individual audit; prior mathematical exposition backlog retained. CI, independent Python and browser checks pending.

## E1 partial pass
Fetched all 35 exercise blocks in chapters 1–5; targeted revisions to calculations, proofs, self-contained prompts and Q5 nesting in chapters 4–5. Not all 35 revised or accepted. Run 126 succeeded. Full per-question acceptance, independent Python/browser checks and mathematical exposition backlog remain open.

## E1 chapter 1 individual source audit
Run 127 success at 3a05173. Criteria 1–10: source review only; browser criterion 9 pending for every question. Python criteria 6–8 N/A for non-code questions. IDs C01-C confirmation: fixed missing mean difference; C01-A advanced: explicit denominator and missingness limitation; C01-Q1: retained, observation scope clear; C01-Q2: retained, aligned arithmetic correct; C01-Q3: retained, finite nonempty assumption in solution; C01-Q4: explicit paired times and missingness; C01-Q5: aligned arithmetic, both range assertions, nested code retained; execution pending. No final acceptance. Existing mathematical backlog retained.

## E1 chapters 2–5 source pass
Run 128 success. Reviewed 28 exercise blocks. IDs C/A/Q1–5 per chapter; modified C02-Q2,Q4,Q5; C03-C,A,Q5; C04-A,Q3; C05-C,A,Q4. Other blocks retained on this targeted pass, not fully certified. Python criteria 6–8 N/A for non-code questions; Q5 source nesting and code-fold confirmed, execution and browser criterion 9 pending. Delimiter parity checked. Full ten-criterion per-ID matrix and final acceptance pending; retain mathematical backlog.

## E2 targeted pass
Fetched 35 exercise blocks C06–C10. Revised C06-Q5, C08-C and Q5, C09-C and Q5. Corrected C08-C rank-one squared error to 1; nested Python in C06/C08/C09. Delimiter parity checked. E1 acceptance and independent execution/browser/public verification pending; Run129 in progress at inspection. Other E2 questions not certified. Retain prior mathematical backlog.

## Exercise browser acceptance gate
Run 130 success at defe3a2; Pages artifact 15963922757. Prior session reported Q5 independent execution/output/DOM checks 11/11, local browser blocked; those reports are not newly reproduced here. Added CI Q5 nested answer/code/output interaction checks at both existing viewport widths for all chapters. New CI result pending; E1 per-ID ten-criterion matrix and E2 remaining source revisions still open. No new acceptance counts. Preserve mathematical backlog.

## Run 131 exercise gate failure
Artifact 15964692486 results.json inspected: 12/38 exercise passes, 22 close visibility timeouts, 4 nesting failures C14/C15 at both widths. Moved C14/C15 Q5 code inside answer and wait for Bootstrap transition completion before subsequent toggles; timing hypothesis pending CI. E1 matrix and C07/C10 revisions remain open. No final acceptance. Preserve prior backlog.

## Run132 evidence and E2 C07/C10 revisions
Run132 at fe61523 success; artifact 15964723550 results.json independently parsed: page passes 20/20 each width; C01–C19 Q5 fold passes 19/19 each width (38/38). Revised C07-C,A,Q1,Q4,Q5 and C10-C,A,Q1,Q4,Q5; display delimiter parity checked. New CI pending. E1 full ten-criterion matrix and independent Python rerun remain open; no final acceptance. Preserve mathematical backlog.

## E1 individual matrix
35 unique IDs audited against ten criteria in exercise-audit-ledger.md at 5f1a67f114de779b736d6f7e84e0567303a7ab76. Run133 success. Six IDs require further source revision; independent execution and per-ID interaction evidence linkage pending. E2 remaining revisions and cumulative deduplication open. Preserve mathematical backlog; no final acceptance.

## E1 six source corrections
C02-C,Q4; C03-A,Q4; C04-Q2,Q3 revised. Self-contained search setting, explicit time population and uncertainty rule, signed improvement definition, cluster resampling assumptions, aligned means, unequal group rates and changed weights. Display delimiter parity and no standalone dollar checked. Previous matrix retained as historical evidence; these six source findings addressed, independent execution and all 35 answer interaction checks pending. E2 and mathematical backlog retained; no final acceptance.

## E1 full answer interaction gate
Added per-ID open/close checks for seven E1 answer blocks per chapter, both viewport widths, preserving Q5 nested checks. Expected 70 records; actual CI evidence pending. Independent Python and matrix finalization, E2 revisions and deduplicated cumulative count remain open. Preserve mathematical backlog.

## E1 Run136 acceptance evidence
Run 47606531681 at 291c145 success. Browser artifact 15969701602 results.json parsed locally: all 35 IDs pass at 1440 and 390 (70/70). Pages artifact 15968759236 extracted; exact Q5 HTML code executed in separate Python processes, all exit 0 and stdout exactly matches HTML: C01 21 6 / 21 0; C02 [.8,.9], .8500000000000001,.8666666666666667; C03 [1,-2,3], .6666666666666666,1.4529663145135578; C04 .04999999999999995,-.3,-.25000000000000006; C05 2,3.4641016151377544 / 2,2. Six source findings corrected at 0252bc7. E1 acceptance scoped to ten criteria, not whole book. E2 and mathematical backlog remain open. Public URL independent inspection pending.

## E2 source corrections
Revised C06-A,Q1,Q3,Q4; C08-C,A,Q1,Q2,Q3; C09-C,A,Q1,Q4 (13 IDs, C08-C and C09-C previously revised). Display delimiter parity and no standalone dollar checked. E2 full matrix, exact independent execution, browser evidence and global deduplication pending. Preserve E1 historical evidence and mathematical backlog.

## E2 matrix and browser gate
35 ID source matrix recorded in exercise-audit-ledger.md. C10-Q5 all iterations table and stdout fixed. Browser gate extended to chapters 6–10, expected 70 E2 records. CI, independent execution, actual browser evidence and global deduplication pending. Preserve E1 and mathematical backlog.

## Run139 E2 evidence and concentrated corrections
Run 47612631048 success. Browser artifact 15972088656 results.json actually parsed: 35 E2 IDs at each width 1440 and 390, all 70 pass. Pages artifact 15971729993 extracted; exact Q5 HTML code executed in five separate Python processes, exit 0, stdout matches after stripping trailing whitespace for all five. C10-Q5 all 28 rows match. E2 scoped acceptance evidence complete. Revised C14-C,Q3,Q5; C16-Q3; C17-C,Q3; C18-Q3,Q5; C19-C,Q3. Delimiter parity checked. C15, C11–13, remaining chapter audit and mathematical backlog remain open. Public URL independent verification pending.

## Concentrated final-chapter corrections
Run140 success at 8efdc25. Revised C12-C, C13-Q1/Q5, C15-C/Q1/Q3/Q5. C15-C uses explicit standalone dataset, not an assumed prior example. Delimiter parity checked. Extended all-answer browser gate through chapter 19 with e3_answer_folds for 11–19 (126 expected). E3 matrix, exact execution and artifact evidence pending; preserve earlier acceptance and mathematical backlog. No completion claim.


## Track A / B — Part IV initial manuscript checkpoint
User approved parallel development. Part IV chapters 20–26 initial manuscripts are staged on a development branch; not integrated into main or accepted. Track A E3 63-item matrix, 126 individual browser records, nine independent Python runs, mathematical backlog remain open. Run141 build/browser/deploy succeeded at baseline 754d8be; artifact contents not independently checked. Next: deepen manuscripts, replace generic diagrams with chapter-specific scientific diagrams, remove duplicate exercises, expand proofs and Python examples, adapt fixed chapter/figure counts and tests without weakening existing checks, integrate only after validation. No completion claim.


## B1.2 integration candidate
Seven chapters expanded with distinct confirmation/advanced exercises, second executable Python example, topic-specific numerical diagrams and additional exposition. Quarto TOC and fixed test counts expanded to 26 chapters, 48 illustrations, 27 browser pages; existing checks retained, B1 answer records separated. Candidate only: CI, independent Python execution, visual inspection, E3 evidence reconciliation and deployment not yet verified. Do not mark accepted. Track A remains open.


## B1.3 — single-cycle development policy
Run142 build/browser/deploy jobs passed at bc867246. Individual E3 and B1 artifact records remain unreconciled. B1.3 expands all seven chapters with mathematical statements/proofs, practical examples and additional executable Python; three interactive labs added using existing controls. Future Parts V–X target 80–90% in one development cycle, one consolidated review, critical corrections and CI before acceptance; defer minor issues. New CI and independent execution remain pending; no quality score asserted. Track A evidence retained.

Run143 failed source delimiter checks in six chapters because replacement collapsed new display delimiters. Corrected using literal callback replacement; tests unchanged. Retry pending.

Run144 source tests, JS checks and Quarto render passed; rendered HTML gate failed at C22 missing lab script. Added existing script inclusion pattern to C22–24; clarified seven Q5 prompts, C24 Q2 and key/area definitions. All 49 answer blocks and 21 Python cells counted in source; independent execution and individual browser evidence still pending. Run142 remains last confirmed deployment. Track A retained. Do not claim 80–90% acceptance until evidence supports it.

## Track B — Part V initial implementation checkpoint (2026-12-06)

Baseline main/checkpoint `2d22350e92801ed5f94a7767c3efeedb48555b8c`, Run #145 success. Confirmed main pointed to that checkpoint before editing. Added ten initial Japanese manuscripts, Chapters 27–36, under the existing Part V (machine learning) scope: learning problem/generalization; linear regression; logistic regression; regularization; nearest neighbors; decision trees; ensembles; k-means clustering; PCA; neural networks. Each chapter includes its own concept SVG, mathematical statements and a collapsible proof, worked explanation, two independently runnable Python cells (including the detailed Q5 cell), and seven individually collapsible answer records. Chapter 36 adds an interactive learning-rate experiment with Play/Pause/Reset. Added Part V to Quarto navigation and the top-page 36-chapter roadmap, dependencies, chapter links, and purpose-specific reading sequences. Expanded source, rendered-HTML, and browser gates from 26 to 36 chapters; retained existing checks and added an explicit Play/Pause/Reset check for Chapter 36.

Local verification: `python -m unittest discover -s tests` passed; independent execution of the 20 Part V Python cells passed with zero exceptions; `py_compile` and `node --check` for the three existing JavaScript assets passed; `git diff --check` passed. Quarto rendering and Chromium checks were not available in the local environment and are delegated to the unchanged GitHub Actions workflow, which runs the full render/HTML/browser suite before Pages deployment. No result is claimed until the workflow completes.

Track A remains open with its original evidence and counts: E3 individual acceptance of 63 questions in Chapters 11–19; 126 open/close browser records; nine independent Python runs and output comparisons; Part IV individual audit reconciliation; mathematical rigor and educational-quality backlog. Do not reset, overwrite, or mark those items complete. Part V is an initial implementation candidate, not an independently accepted textbook. Record the new commit, workflow run, public deployment, and any remaining blockers after CI. No numerical quality score until the integrated checks and critical review support it.

Run #146 on `ef9e963533297526eaba924fc78650b0e2ab3895`: Quarto rendered successfully, but `tests/check_rendered.py` correctly rejected raw fenced-callout syntax in C27. The Q1–Q5 answer blocks were missing a blank line before the callout opening; corrected all ten Part V chapters and strengthened the source test to reject that layout. The Python suite, 20 independent Part V cell executions, and whitespace checks pass again. Browser checks and deployment were skipped because the required HTML gate failed. No existing quality gate was disabled or relaxed. The corrected commit and retry result remain pending; preserve this failed-run record.

## Track B — Run #147 integrated verification and publication

Corrected recovery commit based on `ef9e963533297526eaba924fc78650b0e2ab3895`: `b8fa2afb98a9c0ae072e39a2b52a7979909a54f9`. Run #147 (`47625860593`) completed successfully. The build job passed source/unit checks, JavaScript syntax checks, Quarto render of all 38 book entries (36 numbered chapters plus introduction and supplemental material), and `tests/check_rendered.py`; the Chromium job passed `tests/check_browser.py` at 1440px and 390px for the index and all 36 chapters (74 page/viewport visits), including all seven collapsible answers per numbered chapter and the Chapter 36 Play/Pause/Reset interaction. The browser-quality evidence artifact was uploaded. The deploy job passed and published the Pages artifact.

Live public-site check: the homepage shows Part V in navigation, the 36-chapter roadmap, all ten chapter links, dependencies, and purpose-specific sequences. Opened Chapter 27 from the live navigation; MathJax was rendered, its Q5 answer opened to show output 2.667, and its Python disclosure opened to show code. Opened Chapter 36 on the live site; Play advanced the update count and Reset returned to update 0 with initial loss 4.500. The CI browser test separately verified Pause stability. Public URL: https://chanpiset-dev.github.io/data-analytics-foundation/ .

Part V has ten implemented chapters and passed the integrated build and browser gates. Treat this as a strong initial implementation candidate, not final academic acceptance; a chapter-by-chapter independent mathematical/pedagogical audit has not been performed. Track A remains open and unchanged: E3 63 individual question acceptances, 126 open/close records, nine independent Python executions/output comparisons, Part IV individual audit reconciliation, and the pre-existing mathematics/education backlog. Preserve all those counts and evidence. Current content and test implementation were verified through Run #147; the following recovery-document-only commit will trigger another workflow run, whose result should be recorded on continuation if needed.


## Track B — Run #148 and complete chapter-link audit

Recovery-document commit `dfe72d7c0ecebf1f911647b5e5b7590ce26516a9` triggered Run #148, which completed successfully: source/unit checks, JavaScript checks, Quarto rendering, rendered-HTML validation, Chromium browser checks, and GitHub Pages deployment all passed. A final top-page audit then found the generated sidebar covered all chapters, but the body chapter guide linked only Chapters 1–19 and 27–36. Added direct body links for Chapters 20–26 and a source regression test requiring all 36 numbered chapter paths to appear in `index.qmd`. Run #149 (`47628837505`) on content commit `157d6cc560c0aeb3477537409039604ff19ea486` completed successfully. Source/unit tests, JavaScript syntax checks, Quarto rendering of all 38 book entries, rendered-HTML validation, Chromium quality checks, artifact uploads, and GitHub Pages deployment all passed. The browser suite visited the homepage plus all 36 numbered chapters at 1440px and 390px (74 page/viewport combinations), verified seven answer folds per chapter at both widths (504 open/close sequences), and passed the Chapter 36 Play/Pause/Reset experiment. Browser evidence artifact `15979465957`; Pages artifact `15978384527`. Independently opened the updated live homepage, verified direct links for Chapters 20–26 in the body guide, and followed the Chapter 20 link to its rendered page. The source correction and passing deployment are confirmed; Part V remains an initial implementation, not final academic acceptance. Track A remains open: E3 63-question individual acceptance, 126 browser open/close checks, nine independent Python runs/output comparisons, Part IV audit reconciliation, and the prior mathematics/education backlog.

## Track B — Parts VI–X whole-book initial construction (2026-12-06)

Baseline verified before implementation: `main` checkpoint `241045c79bbf30733f86364244e889ef077b1910`; Run #150 (`47630071041`) passed and recorded the successful prior Run #149 deployment. The recovery document at this baseline retained Part V as an initial implementation and preserved Track A’s open evidence. No formal chapter-level design for Parts VIII–X was present in the repository. User directed the assistant to make the scope judgment and proceed; the following chapter map is therefore an explicit provisional construction decision, not an approved pre-existing outline:

- Part VI, Chapters 37–40: time-series components; stationarity/autocorrelation/seasonality; smoothing and ARIMA; anomaly detection and change points.
- Part VII, Chapters 41–44: generalization and validation design; classification metrics/calibration/thresholds; uncertainty and prediction intervals; data quality, drift, and monitoring.
- Part VIII, Chapters 45–48: potential outcomes and causal effects; randomized experiments and power; causal diagrams/confounding; difference-in-differences and quasi-experiments.
- Part IX, Chapters 49–52: decision theory/expected loss; linear programming; Monte Carlo simulation; inventory and the newsvendor problem.
- Part X, Chapters 53–56: analytical reporting; fairness/privacy/responsible analysis; reproducible pipelines; integrated capstone.

Initial manuscripts now exist for all 20 chapters (37–56), preserving Chapters 1–36 and Track A records. Each new chapter has a learning goal, mathematical framework, a proposition with proof/derivation, worked example, concept SVG, executable Python plot and a Python exercise in the individually collapsible Q5 answer, plus confirmation/advanced prompts and five separately collapsible answer blocks. Central formulas use standalone display LaTeX. The concept SVG labels are topic-specific; charts use explicitly labeled units/conditions. The new chapters are registered in Quarto, linked from the top-page roadmap, and the roadmap now includes dependencies and purpose-based study paths for all 56 chapters.

Quality gates were expanded rather than removed: source chapter/link checks now cover 56 chapters; rendered HTML expects 78 concept illustrations; browser checks expect the homepage plus 56 chapters and exercise-fold checks through Chapter 56. The existing Play/Pause/Reset gate for Chapter 36 remains. A workflow trigger optimization was added: push commits that change only `design/**` skip the full Pages workflow; any content, test, asset, or workflow change still triggers the existing complete CI/deploy gates, and `workflow_dispatch` remains available. This avoids a whole-book build for recovery/audit-only updates without weakening content gates.

Pre-commit local evidence: `python -m unittest discover -s tests` passed (4 tests); independent execution of the 40 new Python cells passed (20 plot cells and 20 Q5 exercise cells); `git diff --check` passed. Local Quarto executable was unavailable, so no local render/HTML/Chromium result is claimed. GitHub Actions render, rendered-HTML gate, browser checks, deployment, and live-site verification are pending until the content commit completes. Treat Parts VI–X as initial structural drafts, not academically accepted chapters. Content depth, topic-specific scientific visualizations, complete proof audit, pedagogical transitions, chapter-specific exercise acceptance, mobile visual review, and public behavior remain in the integrated refinement phase.

Track A remains open and unchanged: E3 individual acceptance of 63 questions in Chapters 11–19; 126 individual browser open/close checks; nine independent Python executions and output comparisons; Part IV individual audit-evidence reconciliation; existing mathematical rigor and educational-quality backlog. Do not mark any of these complete based on Part VI–X construction.


Run #151 (`47634719629`) failed during Quarto execution at Chapter 55 Q5: `ModuleNotFoundError: No module named 'pandas'`. Source/unit checks and the render cells before that point passed; HTML, browser, and deploy jobs were skipped. Root cause: the example introduced a pandas dependency that the existing workflow does not install. Replaced that small data-contract exercise with equivalent standard-library uniqueness and missing-value assertions; did not add a package dependency or change quality gates. Retry is required before rendering, browser, Pages, and live-site results can be reported.


Run #152 (`47635119095`) rendered all 58 Quarto entries successfully, including the corrected Chapter 55 code, but the preserved rendered-HTML gate failed at `_book/book/37-part-6-37.html`: a Matplotlib font diagnostic was embedded in the Japanese plot output. The remaining 19 new chapters also use Japanese plot labels and need the same explicit font selection. Set `plt.rcParams["font.family"] = "Noto Sans CJK JP"` in every newly added plotting cell (including the Chapter 53 plot exercise); the CI workflow already installs and checks this font. Browser and deploy steps were skipped. Re-run all source, render, HTML, browser and deploy gates before public claims.


Run #153 (`47635740132`) passed source/unit checks, JavaScript checks, Quarto rendering of all 58 entries, and rendered-HTML validation. The Chromium run reached all 56 chapters at desktop/mobile widths and verified the new answer folds, but failed the preserved Q5 nesting/output gate only for Chapter 53 at both widths: its plotting exercise returned a figure but no `.cell-output-stdout` element. Added a printed group-mean summary inside that Q5 code cell so both the chart and numeric result are visible within the folded answer. The browser gate was not weakened; repeat the full workflow and record its final result. Pages deployment was skipped after the browser failure.


## Track B — Run #154 integrated build and public verification (2026-12-06)

Run #154 (`47637555628`) on `051994e41c107ded5d8a3dfa904cf6fefcac68bf` passed source/unit tests, existing JavaScript checks, Quarto render (58/58 entries), rendered-HTML quality checks, Chromium checks, and GitHub Pages deployment. Browser evidence artifact `15983336490`; Pages artifact `15982839465`. Parsed the job log: homepage plus 56 chapter pages, 114/114 passes at widths 1440 and 390; all answer-fold records passed (784 total across six historical/current groups), Q5 nested code/output interactions passed for all 56 chapters at both widths (112). The Chapter 36 Play/Pause/Reset interaction passed. This generic interaction coverage does not complete Track A question-by-question E3 academic acceptance or independent output reconciliation.

Live public inspection opened the homepage and followed the Part VI Chapter 37 link to its published page. The sidebar includes Parts VI–X and all 20 new chapter destinations; Chapter 37 renders its display equation and the folded Python cell shows the expected initial closed state. Visual source-to-output reconciliation found two source issues after the passing CI: Chapter 37 prose gave four weekly-demand observations with mean 135, while its plot used six observations (mean 145); and the older top-page “目的別の読み方” still said beginners should read only Chapters 1–19. Both have been corrected in the next content change and require a complete CI/render/browser/deploy rerun. Do not use the earlier live state as verification of those fixes.


## Track B — Run #155 final integrated verification (2026-12-06)

Run #155 (`47639218277`) on content commit `71415eae0325e4b41581326bf59f20067d0abed8` completed successfully. The build job passed the 4-test Python unit suite, JavaScript syntax checks, Quarto rendering of all 58 entries, and the rendered-HTML quality gate. The browser quality gate passed. The deploy job completed successfully through `actions/deploy-pages@v4`. Browser evidence artifact: `15983663614`; Pages artifact: `15983409318`.

Parsed the browser job output rather than inferring from the job conclusion: 57 pages (homepage plus Chapters 1–56) were checked at widths 1440 and 390, for 114/114 passing page checks. Individually collapsible answer checks passed 784/784 across groups E1=70, E2=70, E3=126, B1=98, B2=140, and B3=280. The Q5 Python-code/output interaction passed 112/112 chapter-width combinations. Chapter 36's Play/Pause/Reset experiment passed at both widths. These browser interaction records verify the rendered controls and are not a substitute for Track A's statement-level E3 acceptance or independent Python output comparison.

The live Pages homepage was opened after deployment. It shows Parts VI–X, all 56 numbered chapter destinations, and the corrected beginner path through Chapter 56. The live Chapter 37 page was opened from its homepage link; its display equation, collapsed-by-default Python cell, four-point weekly-demand plot, units and period ticks were visible. The prose says `[120,130,150,140]` has mean 135, and the chart now uses exactly those four values. This confirms the two post-Run #154 findings are corrected in the deployed output.

The earlier failures remain recorded above: #151 missing pandas, #152 Japanese font diagnostic in rendered HTML, and #153 missing stdout for Chapter 53's Q5 cell. Each was fixed without weakening a gate; the complete final rerun #155 passed. The workflow's `paths-ignore: design/**` rule was exercised by the subsequent recovery-only change policy: documentation/audit-only commits skip the expensive Pages build, while book sources, tests, assets, and workflow changes still run the full quality and deployment pipeline; `workflow_dispatch` remains available.

Track A is still open and unchanged: E3 individual acceptance of 63 questions in Chapters 11–19; 126 question-specific browser open/close checks; nine independent Python executions and output comparisons; Part IV individual audit-evidence reconciliation; and the existing mathematical-rigor/education backlog. The Run #155 generic browser coverage does not close these items. Parts VI–X are an initial whole-book structural build. Their provisional chapter map for Parts VIII–X still needs later confirmation/refinement against any authoritative design; systematic chapter-to-chapter dependency checks, deeper proof and teaching review, topic-specific visualization review, and integrated exercise-quality review remain future work. No independent academic review of Part V was performed in this phase.

Latest verified content checkpoint before this recovery-only record: `71415eae0325e4b41581326bf59f20067d0abed8`. Run #155 and deployment succeeded for that content checkpoint. The recovery-document-only commit that follows is expected to skip the full Pages workflow by path filter; it does not change the deployed site.


## Phase 2 — Batch 1 checkpoint (2026-12-06)

Base main verified at `388b3261c2bd299a6e4b0d55593620d3260dd02b`. The review-only branch `review/reader-feedback` was read at `28c2239b7624046039222f98425ae9c87fda40b3`; its directory contained `review_001.md` and `review_002.md`, both copied verbatim to `design/reviews/` on main. Their specific findings and cross-book response are recorded in `design/reviews/phase2-response-batch1.md`.

Batch 1 manuscript edits cover Chapters 1–11: clarify scope, estimands, units, assumptions, interpretation, and transitions; substantially rebuild the Chapter 4 aggregation-reversal worked example and Chapter 5 asymmetric-loss/quantile derivation; and strengthen the definitions/proofs/examples in Chapters 6–11. Python verification executed the 59 Python cells in Chapters 1–11 sequentially in a shared namespace with zero exceptions. `python -m unittest discover -s tests` passed (4 tests), and `git diff --check` passed. Quarto is not installed in the local environment. Quarto render, rendered HTML inspection, browser checks, CI, deployment, and public-site checks are not yet performed; record their actual outcome after the GitHub workflow runs. The Batch 1 content commit SHA is pending at this checkpoint and must be filled after the main update.

This Batch 1 record does not change Track A or mark old audits complete. The 63 Chapter 11–19 question decisions, 126 open/close checks, 9 independent Python/output comparisons, Part IV evidence matching, Part V independent academic review, and other previously recorded residuals remain open. Continue Phase 2 with Batch 2 (Chapters 12–19); use the cross-book reader-feedback rubric and update this document with verified CI/public outcomes and the new checkpoint.


# Phase 2 — all-chapter first pass checkpoint (2026-12-06)

## Current state

Latest verified main: `d7c596897d4621be55b0e91e97f846c9f37d5a88`. Phase 2's broad content-development pass has touched all 56 existing chapters, with no new chapters and no changes to the established book structure. The reader-feedback branch `review/reader-feedback` was read at `28c2239b7624046039222f98425ae9c87fda40b3`; `design/reviews/review_001.md` and `review_002.md` were preserved on main, and their findings were turned into cross-book editing criteria and batch records.

## Batch checkpoints and content scope

- Batch 1, Chapters 1–11: `05c81ac0623958310e6f9bfd1db631032f2faeda`. Clarified scope, estimands, units and assumptions; rebuilt the Simpson reversal example and asymmetric-loss derivation; strengthened set, vector, SVD, calculus, optimization and distance explanations. Review files and response record preserved.
- Batch 2, Chapters 12–19: `29604b23977a578b669f5ef63ce2fbbd92dfc104`. Added probability/distribution examples, covariance and dependent-sample derivations, inference planning and interpretation, selection cautions, and Bayesian predictive dependence.
- Batch 3, Chapters 20–36: `00b386bdfe33ddd350c684426127817297dcd245`. Improved data grain and SQL aggregation, missingness, visualization, leakage, model assumptions, regression, regularization, neighbors, trees, ensembles, clustering, PCA and neural-network derivations.
- Batch 4, Chapters 37–44: `692894e3bccf28d3a9e71c55f4a5223225a05b92`. Expanded time-series assumptions, AR(1) derivation, smoothing weights, tail-risk interpretation, evaluation aggregation, threshold costs, interval distinctions and covariate shift.
- Batch 5, Chapters 45–56: `ae5d26b67cf8ab464651400f0d6f263271f0295f`. Expanded causal estimands and identification, experimental allocation, DAG adjustment, difference-in-differences, decision losses, linear programming, Monte Carlo error, discrete newsvendor conditions, reporting, fairness/privacy, reproducible pipelines and an integrated case study.
- CI corrections: `6bca630ffa1a3e6e115f8167a80d0f3cec27aedc` normalized Chapter 39's NumPy scalar printout; `d7c596897d4621be55b0e91e97f846c9f37d5a88` normalized Chapter 54's Wilson-interval output after the unchanged rendered-HTML guard found it.

Batch notes are in `design/reviews/phase2-batch1-record.md`, `phase2-batch2-record.md`, `phase2-batch3-record.md`, `phase2-batch4-record.md`, `phase2-batch5-record.md`, `phase2-response-batch1.md`, and `phase2-ci-correction-record.md`.

## Verification record

GitHub Actions Run #162, ID `47653733469`, for the latest code commit above completed successfully. Its Python unit tests (4/4), JavaScript syntax checks, full Quarto render, rendered-HTML checks, Chromium browser quality checks, Pages artifact upload, and Pages deployment job all passed. Evidence artifacts: browser-quality-evidence `15990565044`; github-pages `15990192783`. Runs #156 and #157 also succeeded for their respective batch heads. Run #158 was cancelled and is not recorded as a pass. Runs #159, #160, and #161 failed the existing rendered-output guard on NumPy scalar representations; the specific output formatting was corrected in Chapters 39 and 54 without changing or weakening the guard, and Run #162 passed the complete workflow.

The Batch 5 local Python execution record is 24/24 cells without exceptions; the source unit tests were 4/4 and `git diff --check` passed. Run #162 is the integrated Quarto/Python/HTML/browser/deploy evidence. The successful Pages deploy job confirms publication was completed for this commit. Direct manual visual inspection of the live public URL was not performed in this ChatGPT session; do not describe the automated Chromium suite as a manual public-page review.

This update only changes `design/RECOVERY_PROMPT.md`. The existing workflow has `paths-ignore: design/**`; no full-book CI rerun is expected for this documentation-only checkpoint. Do not change the workflow's quality gates.

## Phase 2 progress and remaining work

The all-56-chapter breadth pass is complete. This is not final academic acceptance and does not establish a 9–10/10 quality level. Run #162 proves that the current sources render and pass the configured automated checks; it does not prove every theorem, example, translation, plot or exercise has received independent mathematical and pedagogical review.

Carry these items into the next refinement pass:

1. Audit theorem hypotheses and proofs statement by statement, including boundary cases, counterexamples, notation, and links between assumptions and conclusions.
2. Review first-use definitions, explanatory transitions, numerical units/denominators, local self-containment, and chapter-to-chapter prerequisites. Replace remaining generic boilerplate where it does not explain the chapter's actual limits.
3. Audit source and rendered math across all 56 chapters: Unicode/plain-text math, inline/display choice, aligned multi-line derivations, delimiters, and actual MathJax output. Preserve the LaTeX compatibility checks.
4. Inspect figure semantics, axes, units, scale, labels, captions, math-to-plot consistency, PC/mobile layout, and relevant interactive controls. Run screenshots/visual checks where useful; automated browser success alone is not a complete human visual audit.
5. Review each exercise and folded answer for self-contained prompts, intermediate work, correctness, and coverage of concept, hand calculation, proof, Python and application.
6. Independently compare selected Python outputs and plots with the prose and equations. Quarto execution in CI is not a substitute for a separate analytical output audit.
7. Keep an evidence-backed chapter coverage matrix and phase-by-phase acceptance record. Do not claim overall completion based only on the build or a count of modified files.

Track A remains open and must be carried forward unchanged: (a) the 63 individual acceptance decisions for Chapters 11–19; (b) the 126 individual browser open/close checks; (c) the nine independent Python executions and output comparisons; (d) Part IV evidence reconciliation; (e) the independent academic review of Part V; and (f) the other previously logged mathematical and pedagogical residuals. Only mark an item complete after attaching its specific evidence.

## Next action

Begin Phase 2 refinement with the chapter coverage matrix and the highest-risk proof/notation gaps, without repeating the initial edits. Keep the next work grouped by chapter batches, update the relevant batch ledger, preserve Track A, and record source execution, Quarto render, HTML checks, browser checks, CI, deployment, and live-site review as separate evidence categories. Latest code checkpoint: `d7c596897d4621be55b0e91e97f846c9f37d5a88`. The Recovery Prompt consolidation itself is recorded in documentation-only commit `03956d6ac858f0479a56e881690efd5c15001aa2`.


## Phase 2B — Batch 1 checkpoint (2026-12-06)

Latest code checkpoint: `ba11db87c31b3e8dc23adb435451081875240823` (Run #163, ID `47663283294`, all jobs successful). This commit follows the verified Run #162 baseline `d7c596897d4621be55b0e91e97f846c9f37d5a88` through main `06960785fb03334b19ab8dc4f37a794d5a8f5af4`. The reader-feedback branch head `b1dfab11c132f48d6627ec11f58ef370cafb0d2a` was read; review_001–review_008 are preserved on main (001–002 were already present; 003–008 were added), with a per-item status crosswalk at `design/reviews/phase2b-review-crosswalk.md`.

This first refinement batch changed Chapters 37–56: chapter-specific limits/assumptions and transitions replace repeated boilerplate; targeted mathematical and educational corrections were made in Chapters 38, 39, 42, 43, 46, 48, 49, 52, and 54; Chapter 56 is now a reproducible 48-week synthetic demand-planning case with time-ordered train/selection/calibration/test windows, naive/model comparison, empirical residual interval, held-out evaluation, asymmetric inventory decision, labeled figures, and worked exercises. See `design/reviews/phase2b-batch1-record.md` for details and the crosswalk for review coverage. This is targeted refinement, not full acceptance of Chapters 20–56 or all 56 chapters.

Validation is recorded by category: source tests 4/4; independent execution of 40/40 Python cells in Chapters 37–56 without exceptions; `git diff --check` passed; local Quarto was unavailable. Run #163 passed both build and deploy: unit tests, JavaScript checks, Quarto render, rendered-HTML checks, Chromium/browser quality checks, Pages artifact upload and deployment. Artifacts: browser-quality-evidence `15993967755`; github-pages `15994262708`. A separate manual live-site check confirmed the homepage navigation and Chapter 56 equation, plot, collapsed code, and individual Q5 answer interaction; its displayed output matched `[55.0, 17.0, 9.0] 140`. This was not a manual audit of every published chapter. Public URL: https://chanpiset-dev.github.io/data-analytics-foundation/book/56-part-10-56.html.

Review_008's P0 items addressed in this batch are the Chapter 43 interval proof/assumptions, Chapter 46 theorem conditions, Chapter 48 identification assumptions, Chapter 49 action/loss existence conditions, Chapter 52 marginal-cost condition, Chapter 54 FPR definition/aggregation, and Chapter 56 causal-identification counterexample. Additional targeted P1 fixes are in Chapters 39 and 42. Remaining review_008 chapter-level suggestions and acceptance conditions are itemized in the crosswalk; they are not complete merely because these initial changes passed CI.

Open work: broad chapter-by-chapter mathematical proof and hypothesis review; all-56 source and rendered-LaTeX/layout audit; deeper chapter-specific cases, visuals, Python/SQL, and exercises; manual PC/mobile visual and interaction review beyond Chapter 56; review_003 Chapter 5 RMSE decomposition; review_006 beginner skip route; review_007 cross-book notation policy; and remaining items in reviews 001–008. Track A remains open unchanged: 63 Chapter 11–19 question decisions, 126 individual open/close checks, nine independent Python/output comparisons, Part IV evidence reconciliation, Part V independent academic review, and previously recorded mathematics/education backlog. No 9–10/10 completion claim is made.

Workflow configuration at `.github/workflows/pages.yml` ignores `design/**` changes for workflow triggers. Therefore recovery/audit-only updates do not request another full-book render; source changes still use the existing complete quality gates. No checks were disabled or weakened. Continue with the next Phase 2B chapter batch and update the crosswalk/ledger with evidence, keeping source execution, Quarto, HTML, browser, CI, deployment, and manual public inspection distinct. Latest code checkpoint: `ba11db87c31b3e8dc23adb435451081875240823`.

## Phase 2B — Batch 2 checkpoint (2026-12-06, Run #167)

**Latest verified deployed code commit:** aeca951ac943ed78b049b96027514f314032c795  
**Latest verified CI:** GitHub Actions Run #167 (47677814197), success including Pages deployment. Preserve failed Runs #164–166 and their fixes in design/reviews/phase2b-batch2-record.md.  
**Public site:** https://chanpiset-dev.github.io/data-analytics-foundation/

### Batch 2 scope and evidence

- Chapters 20–36 received 17 applied analysis cases; 58 Python cells were independently executed with zero exceptions. Existing unit tests passed 4/4; JavaScript syntax checks, Python compilation, and git diff --check passed.
- Common CSS/MathJax settings and browser gates were changed for display-math indentation, spacing, and mobile overflow. Run #167 rendered 58 Quarto entries; HTML checks passed; Chromium visited 114/114 pages (home plus 56 chapters at desktop/mobile). All 112 chapter/view routes and all 112 math records passed.
- Measured display-math indentation was 1.4992536–1.4998674em, max combined vertical margin/padding 0.55em. There were 626 visible and 324 collapsed display formulas; page-level horizontal overflow gate passed. Chapter 5 had 21 visible/10 collapsed display formulas at both widths. Screenshots are in workflow artifact 16000242078.
- Pages deployment completed successfully. Local Quarto was unavailable. The environment went offline before we could retrieve and visually compare the post-change screenshots; Chapter 5 before/after visual acceptance remains partial.
- Item-by-item review_001–008 states are in design/reviews/phase2b-acceptance-matrix.md; cross-review implementation/status is in design/reviews/phase2b-review-crosswalk.md.

### Still open

- Complete the semantic all-56-chapter inline/display LaTeX audit and proof/derivation review. Review_003 RMSE decomposition and associated Chapter 5 numerical review remain outstanding.
- Independently verify the remaining review_008 chapter-level requests, practical cases, chart interpretation, exercise answers, and Chapter 56 integrated case. The matrix marks items partial unless actual evidence meets the acceptance condition.
- Compare Chapter 5 before/after screenshots visually and inspect the live page manually; screenshots are stored but were not visually reviewed in this run.
- Preserve Track A unchanged: 63 individual acceptances (Chapters 11–19), 126 individual browser open/close checks, 9 independent Python/output reconciliations, Part IV audit-evidence reconciliation, Part V independent academic review, and legacy mathematical/pedagogical backlog remain open.
- No completion score is assigned based on CI alone. Phase 2B remains in progress.

### Next action

Continue Phase 2B with a substantive batch on Chapters 37–56, using review_008.md as the chapter-level checklist. Keep content review, Python execution, HTML/rendering, browser interaction, CI, deployment, and manual visual inspection as separate evidence categories. Maintain the acceptance matrix, preserve Track A, and update this recovery file only after concrete source changes and verification.

## Phase 2B Batch 3 — Run #173 recovery checkpoint (2026-12-07)

Run #173 (`47741080880`) succeeded for source commit `28a31a141b15ac5e07f986f74f2cccdc3e0a99f4`. Both build and deploy jobs passed. The workflow passed Python unit tests (4/4), JavaScript syntax checks, full Quarto render, rendered-HTML checks, Chromium browser quality checks, Pages artifact upload, and Pages deployment. Browser artifact: `16027011194`; Pages artifact: `16026164913`. Public URL: https://chanpiset-dev.github.io/data-analytics-foundation/.

Run #173 executed 114/114 browser visits (home plus 56 chapters at desktop/mobile widths). Chapter 5 evidence: 27 visible and 10 folded display equations; computed indent 1.4992536–1.4998674em; maximum display-math spacing 0.55em desktop and 0.40em mobile; page-level horizontal overflow check passed. Mobile includes 13 local math-scroll components for long equations; these are local scroll areas, not page-level overflow. The run checked 182 local Chapter 5 links, the first-read note, answer folds, and loss-lab formula, cost-parameter endpoints, symmetry, displayed values, line style, and Reset.

Direct live-page manual review on 2026-12-07 checked Chapter 5 §5.4 on PC. At `c_u=5,c_o=1`, the page displayed `L(+2)=10,L(-2)=2`; at `c_u=c_o=5`, both were 10; Reset restored `c_u=3,c_o=1` and values 6 and 2. The equation, units, axes, and legend were visible. The homepage confirmed Part I–X navigation, all 56 chapter links, and purpose-based learning sequences. This was a manual PC review, not a manual mobile or full-book visual review. Run #167 and #173 screenshots at matching 1440px and 390px widths were later visually compared; however, #167 already contained the 1.5em math-indent change, so the pair is not a valid pre-/post-CSS baseline and review_004 item 004-F remains partial.

Run history is preserved: #168 failed during Unicode transfer; #169–#172 failed in browser assertions, with #172 traceback identifying a brittle assertion that required separate “Part II” and “Part III” strings. The accepted text says “Part II・III”; #173 fixed the assertion to match that wording. No quality gate was disabled or weakened.

### Review acceptance and open work

Reviews 001–009 were fetched from both `main` and `review/reader-feedback`. Main review_006 is newer and remains authoritative (blob `bc0e1df3caa4116b6bfc3bcb7eacfb4931d07db0`; review-branch blob `47588e950079e1809d31b324e7454a80a1d60c03`). Review_009 matches on both refs (`27214b9a8690dae84a9f125d8fb124bf140895e1`). Run #173 updated the row-level statuses in `design/reviews/phase2b-acceptance-matrix.md` and narrative in `design/reviews/phase2b-review-crosswalk.md`; batch details are in `design/reviews/phase2b-batch3-record.md`.

Completed evidence includes Chapter 5's RMSE decomposition and representative loss/weekly-demand visuals, all 205 Python cells across 56 chapters in chapter-isolated namespaces with no exceptions (prior batch record), Run #173 render/HTML/browser/deploy, the Chapter 5 interactive control checks, and a direct public PC review. This does not establish full academic acceptance.

Open: identify a genuine pre-CSS Chapter 5 screenshot baseline for 004-F; manual mobile visual review; semantic figure and notation audit across all 56 chapters and supplement; independent statement-level proof/hypothesis/boundary review; local self-containment, teaching transitions, and exercise/answer acceptance; remaining review_008 chapter-level requirements. Do not rate the textbook 9–10/10 or claim Phase 2B completion without these acceptance records.

Track A remains unchanged and open: (a) 63 individual exercise acceptance decisions for Chapters 11–19; (b) 126 individual browser open/close checks; (c) 9 independent Python executions/output reconciliations; (d) Part IV evidence reconciliation; (e) Part V independent academic review; and (f) existing mathematical/pedagogical residuals. Do not treat this batch as evidence that these are complete.

The only commits after the verified source checkpoint update `design/**`. `.github/workflows/pages.yml` explicitly has `paths-ignore: design/**`; therefore these documentation-only updates do not require a full-book CI rerun. The last verified content/deploy checkpoint remains `28a31a141b15ac5e07f986f74f2cccdc3e0a99f4`. At restart, fetch `main` HEAD to resolve the exact documentation checkpoint SHA. Next: continue the remaining Phase 2B work from review_008's open chapter requirements and all-figure/notation audit. Keep local Python execution, source tests, Quarto, rendered HTML, automated Chromium, direct public manual review, CI, and Pages deploy in separate evidence categories.


## Final public-page and records checkpoint — 2026-12-07

No source implementation or CI was repeated. The published site was directly opened at Chapter 5 §5.4 on desktop and visually checked: the displayed loss formula, units, axes, legend, parameter values, and chart were visible together. Moving the underforecast coefficient to its maximum showed `L(+2)=10,L(-2)=2`; setting both coefficients to their maximum showed 10 on both sides; Reset returned to `c_u=3,c_o=1` and values 6 and 2. The desktop review confirms the live interactive state. Run #173's 390px Chromium checks and screenshot artifacts are recorded separately; direct public mobile visual review is still open.

The matching-width Run #167/#173 screenshots at 1440px and 390px were visually reviewed. This comparison is useful for checking the rendered pages, but it is not a before/after comparison of the math-indent CSS because Run #167 already had the 1.5em indentation. Acceptance-matrix item 004-F therefore remains **partial** until a valid pre-CSS baseline is found.

Updated records: `design/reviews/phase2b-acceptance-matrix.md` now reflects the screenshot evidence and its limitation; `design/reviews/phase2b-review-crosswalk.md` is aligned. Matrix commit: `64cdcda56205575e16b66a9fee48356b3e99a573`; crosswalk commit: `1aee0c5b0566f9335f852e6b38afd556df69a49f`. This recovery update follows those docs-only commits. `.github/workflows/pages.yml` ignores `design/**`, so no additional full-book CI run was triggered or needed. The last verified content/Pages commit remains `28a31a141b15ac5e07f986f74f2cccdc3e0a99f4`, Run #173.

Phase 2B remains **in progress; no overall academic score or completion claim**. Run #173's configured checks and the representative public desktop interaction are accepted evidence for their specific criteria, not a substitute for book-wide academic review. Open Phase 2B work remains: valid pre-CSS screenshot baseline for 004-F, manual mobile visual review, all-book semantic figure and notation inspection, statement-level proof/hypothesis/boundary review, exercise/answer acceptance, and remaining review_008 chapter-level conditions.

Track A remains open and unchanged: 63 exercise acceptances for Chapters 11–19, 126 individual browser open/close checks, 9 independent Python/output reconciliations, Part IV audit-evidence reconciliation, Part V independent academic review, and prior mathematical/pedagogical issues. Do not remove or mark these complete without their own evidence.

At restart, fetch `main` HEAD and review the matrix before choosing the next batch; the recovery file cannot include its own resulting commit SHA.