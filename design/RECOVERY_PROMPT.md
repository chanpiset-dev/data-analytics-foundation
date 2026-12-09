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

全19章の見出し・定義・定理/命題・証明・実例・概念SVG・Pythonセル・解答ブロックを調査。章単位の概念対応表 design/concept-coverage-matrix.md を新規作成。今回の内容改訂は第5章（誤差指標の定義）、第9章（全微分可能性と連続性の定理・証明）、第16章（確率収束と分布収束の定義）、第18章（有意水準・p値・検出力の定義）、第19章（事前分布・尤度・事後分布の定義）。新章なし。主な既存図・Python・演習を保持。全概念の一対一対応・数値図の独立再計算・公開実機での全章目視は未完了。品…12600 tokens truncated…view, and other previously recorded residuals remain open. Continue Phase 2 with Batch 2 (Chapters 12–19); use the cross-book reader-feedback rubric and update this document with verified CI/public outcomes and the new checkpoint.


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
## Phase 2C — Batch 1 作業再開メモ（2026-12-07）

この記録はmain `28df08df823fdc874573c0da6e1466c05f581157`とreview branch `2f68bfc9a461ac984a5c39a8c0a0218a53ab0ccb`を確認して開始した。review_010・011をmainへ統合し、review_001〜009とTrack Aの未完了状態を維持した。review_006はmain側の最新版を保持。Part XI/XIIは`_quarto.yml`に未登録の案として残し、新章を追加していない。

第20〜56章を対象に、全56章の独立した問い導入とそのソース検査を追加し、20〜35の概念別例、36の目的関数整合、39〜56の重点項目を改訂した。章別範囲と証拠は`design/reviews/phase2c-chapter-coverage.md`、最新項目の受入状態は`phase2b-acceptance-matrix.md`、要点は`phase2c-batch1-record.md`を参照する。

ローカル証拠は37/37 Pythonセル実行成功（17章）、unit tests 5/5、`node --check assets/concept-labs.js`、`py_compile`、全56章のSVGソース構造パース、`git diff --check`成功。Quartoが利用できず、HTML、Chromium、CI、Pages、公開画面の証拠はまだない。次は最新mainを再取得して差分を確認後、通常のnon-force反映を行い、CIのQuarto/HTML/Chromium/デプロイ結果を確認する。CI失敗時はログから修正する。公開後は第5章のMathJax操作、第36章の5学習率、第39/40/47/48/50/53/56章の図・数式をPC/モバイルで確認し、復旧記録とマトリクスをCI Run ID・デプロイSHAとともに追記する。

### 未完了状態（消さずに継続）

- Phase 2C全体の内容深化と独立学術受入は進行中。レビュー011-P1-07・09・10は部分/未対応。
- review_010の全体質問型Partロードマップは未実装。Phase 3で実施。Part XI/XIIは設計案。
- review_011-P0-01及びP1-02〜06/08/11は実装箇所があるが、HTML・Chromium・公開受入待ち。
- 第20〜56章の全定義・定理・証明・例・演習を独立に受入したわけではない。
- Track Aは全項目未完了のまま保持：第11〜19章63問、126件の個別開閉、Python9問の独立実行照合、Part IV個別証拠、Part V独立学術レビュー、その他の記録済み課題。
- Phase 3（全体統合・導線）、Phase 4（最終品質評価）を維持。全体品質点は未評価。


## Phase 2C Batch 1 — Run #174・公開受入記録（2026-12-07）

Run #174（ID `47752511270`）は教材コミット `d0e3a12dc50ca3e239f1e9ef7134098d75f0d792` に対してbuildとPages deployの両方が成功した。Python unit tests、JavaScript構文検査、Quarto render、HTML検査、Chromium検査、Pages artifact作成、deployを確認した。Browser artifactは `16030714482`、Pages artifactは `16031990081`。

- **ソース・コード検証（ローカル）**：Python 37/37セル（第36・39〜56章の対象17章）、unit tests 5/5、JavaScript構文、Python構文、全56章のSVGソース構造、差分検査が成功。第20〜35章の全掲載Pythonセルまでは独立実行していない。
- **Quarto/HTML（CI）**：全体renderと `tests/check_rendered.py` が成功。HTML検査の通過は数式の数学的意味や図の教育的妥当性を証明するものではない。
- **Chromium（CI）**：`tests/check_browser.py` が成功。ホームと56章をPC 1440px・モバイル390pxで各検査し、合計114ルート/幅の検査が通過。ページ幅、数式、リンク、図、問い導入、コード折り畳み、主要な操作図を対象とする。これはCI上の自動検査で、全ページの人手による目視とは区別する。
- **公開画面（人手・PC）**：第56章の問い、MathJax、評価区分、費用感度表・Python出力、章ナビゲーションを目視確認。第36章は `L(w)=\frac12(w-3)^2` の曲線と最小点、学習率 `\eta=1.5` の収束表示（`w≈3`、損失ほぼ0）、Play/Pause/Resetを確認。第5章は `c_u=5,c_o=1` 操作時に組版済みの `L(e)` と `L(2)=10,L(-2)=2` が更新され、Resetで `c_u=3,c_o=1` に復帰することを確認。
- **公開画面（モバイル）**：390pxの自動ブラウザ検査は成功。人手によるモバイル目視は未実施。

### レビュー状態の更新

review_011-P0-01は数式・描画・数値更新をCIと公開画面で確認済み。P1-08（第5章の動的MathJax）とP1-11（全56章の問い導入）はCIと該当サンプルの公開画面で検証済み。P1-02〜06は対象原稿の改訂と自動render/HTML/ブラウザ検査を確認したが、時系列・因果・報告・統合ケースの独立学術受入は残る。P1-07とP1-10は一部図・演習が固有化され、全章の意味監査は部分対応。P1-09の全56章意味的数式監査は未完了。review_010の質問形式Partロードマップも未実装。項目単位の状態は `design/reviews/phase2b-acceptance-matrix.md` と `phase2b-review-crosswalk.md` を参照。

**Phase 2Cは継続中。第20〜56章の本格的な内容深化、定理・証明・演習の独立受入、図の意味監査を完了したとは判定しない。** 第37・38章を含め、今回の変更が問い導入中心の章がある。review_008/011の章別条件、全体の章間接続、日本語・数式の意味的監査、読者受入を続ける。

Track Aは未完了のまま保持する：第11〜19章の63問受入、126件の個別開閉、Python9問の独立実行照合、Part IV監査証拠、Part V独立学術レビュー、過去の数学・教育残課題。Phase 3は全体統合・依存関係とreview_010ロードマップ、Phase 4は最終品質評価として維持する。

レビュー・監査記録のみの更新はworkflowの `paths-ignore: design/**` に該当するため、全章のCIを不要に再実行しない。次の教材ソース変更では関連するゲートを実行する。

## Phase 2C Batch 2 — 第37・38章の追加深化（2026-12-07）

教材コミット `92ee8a44b09c593968db92e97d0ea0c77afb1a23` はmainに反映済み。第37章に季節成分の和ゼロ制約だけではトレンド・季節分解が一意に決まらないことの代数的説明と、販促・季節性の交絡への実務上の含意を追加。第38章にIID水準の1階差分が理論ラグ1相関 `−1/2` を持つ導出・折り畳み証明、seed 38の200,000組シミュレーションと散布図を追加し、標本相関 `−0.5014` を確認した。追加セルの独立実行、Python unittest 5/5、`git diff --check` は成功。

GitHub Actions Run #175（ID `47756276669`、教材SHA `92ee8a44b09c593968db92e97d0ea0c77afb1a23`）確認時点で、全章Quarto render・HTML検査は成功し、Chromium browser quality checksを実行中。次にRun #175のChromium、Artifacts、Pages deployの完了を確認し、公開第37・38章を確認すること。完了状態を確認後に本節へ追記する。

Phase 2C全体の完了判定ではない。第20〜56章の本格展開は継続し、第37・38章も独立学術受入・全演習の詳細確認は残る。review_001〜011とTrack Aの既存未完了事項、第11〜19章63問・126開閉・Python9問、Part IV監査、Part V独立学術レビューを維持する。Phase 3（統合改善）とPhase 4（最終品質監査）を次工程として保持する。


## Phase 2C Batch 2 — Run #175 確定（2026-12-07）

先行する「Run #175実行中」の記述は完了前の状態記録であり、以下の結果で更新する。教材ソースコミット `92ee8a44b09c593968db92e97d0ea0c77afb1a23`、Run #175（ID `47756276669`）は全成功。Python unittest 5/5、JavaScript syntax checks、全章Quarto render、HTML検査、Chromium 114/114（ホーム＋56章をPC・モバイル390px）、Pages artifact/deploymentを確認。公開PCで第37章の式・説明と第38章の証明・シミュレーション図・出力を確認しMathJax errorは0。公開モバイルの手動目視は未実施。

mainの検証済み教材チェックポイントは `92ee8a44b09c593968db92e97d0ea0c77afb1a23`。この後の設計・監査記録更新は `design/**` を対象外とするworkflow設定のため、新たな全章CIを起動しない。最新main SHAはGitHubで再確認すること。

Phase 2Cは継続中。第20〜56章全体の深い内容展開、review_001〜011の全受入、全図と演習の意味的監査、独立読者レビューは未完了。今回のCI成功を学術的完成判定に使わない。Track Aの63問・126開閉・Python9問・Part IV証拠照合・Part V独立レビューを保持する。Phase 3統合とPhase 4最終監査を続ける。


## 最終復旧チェックポイント — Batch 2記録確定（2026-12-07）

- 教材・CI・公開検証済みコミット：`92ee8a44b09c593968db92e97d0ea0c77afb1a23`（Run #175成功）。
- Batch 2の章別受入記録、クロスウォーク、カバレッジ表をRun #175結果に合わせて確定。今回の監査記録更新自体は`design/**`で、Pages workflowの`paths-ignore`対象。教材CIの再実行は不要。
- このRECOVERY更新直前に確認したmain SHA：`6ba3e78bbafe365ca006a7de0aa2a89cc9aea2c6`。この追記を含むコミットが新しいmain復旧点となる。
- 次回はこの最新mainを起点に、Phase 2C全体（特に第20〜56章の未完了の内容深化）を継続する。Phase 2Cは未完了。第11〜19章63問・126開閉・Python9問、Part IV監査照合、Part V独立学術レビュー、review_001〜011の未対応項目、公開モバイル手動目視、全章の数学・教育・図の意味受入を維持する。Phase 3統合改善とPhase 4最終品質評価も維持する。

## Phase 2C Batch 3 — Run #176 失敗復旧中

Batch 3の教材・記録コミット `eaeeda7edd00c33cc9ddd6a952c8cacd6a376f10` に対するActions Run #176（ID `47776048324`）は、Python unit tests 7/7、JavaScript構文、全章Quarto renderを通過した。`tests/check_rendered.py`が第22章の新規図における日本語フォント診断を検出して失敗し、Chromium・Pagesへ進んでいない。第22章追加セルに既存CIのNoto Sans CJK JPフォント指定を加えた。最新mainを確認し、その修正とこの記録を通常の非force GitHub API経路で反映し、新CIのHTML/Chromium/Pages結果を追記する。

## Phase 2C Batch 3 — Run #177後の再開点

修正コミット `6b49c4ff0bfa10d4eee0f1acd29f17924b26c56a` のRun #177（ID `47776850718`）はunit tests 7/7、JS構文、全章Quarto renderを通過したが、第36章JavaScript内のescaped MathJax delimiterをHTML検査が検出して失敗した。Chromium/Pagesは未実施。品質ゲートは維持し、文字コードから区切りを実行時に組み立てる修正を追加した。

第27〜35章にモデル選択の楽観性、回帰の交絡バイアス、分類閾値と費用、Ridge/Lasso、kNN平滑化、Gini減少、アンサンブル誤差相関、クラスタ数、PCAの予測信号損失に関する導出・図・具体例を追加。既存分も含めPython 36/36セル、unit tests 9/9がローカル成功。次のRunでQuarto/HTML/Chromium/Pagesと公開確認を行う。

本Batchの範囲は第20〜35章と第36/38/42/56章の指定修正。第41〜52章を含む第20〜56章全体、review_008/011の独立受入は未完了。Track A（63問、126開閉、Python9問、Part IV証拠照合、Part V独立レビュー）を保持し、Phase 3統合・Phase 4最終品質評価を維持する。Run #177は失敗記録であり成功扱いしない。

### Batch 3 Part VII追記

第41〜44章に評価分割、PPV、split conformal、重要度重みESSの導出・例・図を追加。Python 12/12セルとunit tests 10/10がローカル成功。Run #178（教材SHA 9ffe47da3ff2b82f6fa8adf3a62631acd893d5cf）はQuarto/HTML検査成功後にChromium確認中。

第20〜35章・第41〜44章と指定4章の修正は今回範囲。第45〜55章を含む第20〜56章の全章受入、review_008/011独立学術受入は未完了。Track A（63問、126開閉、Python9問、Part IV証拠照合、Part V独立レビュー）を維持する。Phase 3統合・Phase 4最終監査を残す。Run #177は失敗記録のまま。


## Phase 2C Batch 3 再開 — 2026-12-07

現mainの確認済み復旧点は `5020319faff88f1d5e221a41234c3c018ad7ef90`。Run #180（ID `47782841901`、commit `20629c02bbe6beea5a711bdc6ae79b9f410cf910`）はPython tests、JavaScript検査、Quarto render、HTML検査成功後にChromium失敗。1440px・390px双方でホームの`.whole-book-roadmap`は1件ずつ描画されたが、カード12件・リンク10件・予定Part2件のDOM件数が全て0だった。Pagesデプロイは未実行。CIログに基づき、raw HTMLに含まれる4スペース字下げをQuarto/Pandocがコードブロックとして解釈したと判断し、タグを字下げなしで記述する修正とsource regression testを追加した。受入件数条件は変更していない。

Part IX第49〜52章はcommit `5020319faff88f1d5e221a41234c3c018ad7ef90`でmain反映。期待費用閾値、線形計画の双対価格、モンテカルロ標本誤差分布、ニュースベンダー臨界分位点を数式・具体例・図・Python・章固有演習へ接続した。掲載Pythonは10/10セルを実行し、SVG XML、unit tests 11/11、`git diff --check`成功。ローカル環境にはQuartoがないためQuarto・HTML・ブラウザはCIで確認する。Part IXの独立学術受入は未完了。

次はロードマップ修正版をmainへ通常更新し、新RunでPython・Quarto・HTML・Chromium・Pagesの全結果を確認する。成功後、最新公開URLをPC/390px相当で実際に開き、Partカード、リンク、数式、図を確認してから受入表を更新する。Phase 2Cは未完了。review_001〜011、Track A（第11〜19章63問、126件の開閉、Python9問、Part IV証拠、Part V独立レビュー）、第20〜56章の独立学術受入、全図の意味確認、Phase 3統合、Phase 4最終品質評価を維持する。

## Run #180後の修正版 — mainチェックポイント `8d66189fbcaf9d379adb7d16e48b43350db72be0`

Run #180の診断で、PartロードマップのHTML要素が4スペース字下げによりコードブロック化し、Chromium DOMから全カードが消えていた。index.qmdのカードHTMLを左端から記述するよう修正し、`tests/test_source_math.py`に字下げ退行検査を追加した。受入条件（PC/モバイル各12カード、10リンク、予定Part2件）を維持。source unit tests 11/11と`git diff --check`はローカル成功。Quarto/HTML/Chromium/Pages再検証はRun #182待ち。

Run #181（commit `5020319faff88f1d5e221a41234c3c018ad7ef90`）はPart IX内容のCIを実行中。Run #182（commit `8d66189fbcaf9d379adb7d16e48b43350db72be0`）はGitHub ActionsでRun #181の完了待ちとしてキューに入った。Run #181はロードマップ修正前ソースを対象とするため、最終受入はRun #182の結果で判断する。現時点でRun #181/182の成否、Pages公開、実画面の再受入は未確認。Run #180は失敗のまま保持。

Part IX第49〜52章の原稿修正はmainに反映済み（commit `5020319faff88f1d5e221a41234c3c018ad7ef90`）。内容・ローカルPython10/10・SVG XML・unit tests 11/11の記録は受入表を参照。公開受入と独立学術受入は未完了。Track A全項目、review_001〜011、後半章の内容深化、Phase 3/4を維持し、CI成功だけで学術品質を完了としない。

## 2026-12-07 追補 — 現在の教材チェックポイント `5ad27b2dd943e4439d3ae4b211bdf3c7499559b7`

Run #180のDOM診断後、ロードマップのカードとソース退行検査を修正している。途中でRun #182（commit `8d66189`）とRun #183（commit `707955d`）は後続pushによるActionsの直列キュー更新でcancelledとなった。`707955d`は旧treeを基にした記録コミットで、ロードマップ修正を一時的に含まない状態だったため、現在のmain `707955d`を親とする通常コミット `5ad27b2`でindex.qmd・テスト・review対応記録を再適用した。強制更新はしていない。Run #184（commit `5ad27b2`）がRun #181の完了待ちでキューに入っている。Run #181（commit `5020319`）はPart IX内容を含む修正前ロードマップのビルドを実行中。Run #182/183のキャンセルは失敗ではなく、未検証状態として保持する。

現状、Run #180はブラウザ検査失敗、Pages未実行。Run #181は実行中、Run #184は最新修正版で実行待ち。Run #184のPython・Quarto・HTML・Chromium・Pages結果が確定するまで公開受入を行わない。ローカルunit tests 11/11、差分空白検査は成功している。次はRun #181および#184のログを確認し、特にホームの12カード/10リンク/予定Part2件がPCと390pxで表示され、10リンク先が応答することを確認する。その後に公開URLを実画面で確認し、この結果を受入表へ更新する。

## 第49章SVGの数値整合性修正（次の教材コミット）

第49章の手動比較で、SVGの線座標と凡例が逆転していたことを発見した。通常発注の$60p$は青線として$(p,C)=(0,0)$から$(1,60)$へ、緊急発注の$12(1-p)$は橙線として$(0,12)$から$(1,0)$へ描くよう修正。交点$p=1/6$の座標はSVG上$(105,138.3)$で数式と一致する。図の直前に両費用式と定義域を記載し、ソーステストへ式・線・凡例の一致検査を追加。unit tests 11/11、diff checkはローカル成功。次の教材コミットでCI再実行予定。既存Run #184は古いSVG版でキュー中のため、新コミットのActions結果を確認するまで受入しない。


## Run #185 診断 — 2026-12-07

Run #185（教材commit `e91a54b06d688a16efe11fea812d9ea6494cbcc7`）はunit tests、JavaScript、Quarto render、生成HTML検査に成功。ChromiumはPart I〜Xのロードマップカード12件・リンク10件・予定Part2件の件数ゲートを通過したが、リンク先検査で失敗。ログ上の`href`は`http://127.0.0.1:<port>/book/01-analysis.html`という絶対URLだった一方、検査が常に`{base}/{href}`を作り、二重にserver originを前置して404を発生させた。これはテスト側URL構築の誤りとして修正し、同一localhost originの絶対URLはそのまま要求し、GitHub Pagesの既知ベースURLはローカルの`_book`へ写像、相対URLはローカルbaseへ解決するようにした。未知の外部hostは許可しない。受入条件を削除・緩和せず、source testを追加。Run #185はPages未実行。修正後の新CIと公開受入は未完了。

現在のsource checkpoint: `e91a54b06d688a16efe11fea812d9ea6494cbcc7`。次はこの修正を最新mainの親に反映し、CI Run #186のPython/Quarto/HTML/Chromium/Pages結果を確認する。全体のレビュー受入、公開画面確認、数学・教育的独立受入は継続未完了。

## Run #186 — ロードマップ検査修正の受入・現状

source checkpoint `67a35879a3a84ed83377d5a01b14363470ed2f40` のActions Run #186（ID `47809082676`）はBuildとDeployの両job成功。unit tests 12/12、JavaScript構文、Quarto全章render、HTML検査、Chromium全ページ検査、Pages artifact upload、Pages deployが成功した。ChromiumではPC 1440pxとmobile 390pxでロードマップ12カード・リンク10件・予定2Part、配置とリンク先応答を検査するゲートが通過。Run #185で発見した絶対URLへbaseを二重付与する検査バグは修正し、受入条件は維持した。

公開デプロイ自体は成功。ただし、この環境では公開URLを開くWeb取得が「URL is not accessible via this tool」で拒否され、検索にも結果がなく、更新後の公開HTMLの直接取得・視覚確認は実施できていない。従ってCI内ChromiumとPages deployは検証済み、公開画面の手動/独立確認は未検証と区別する。

Phase 2Cは継続中。review_001〜011全体、後半章の数学・教育品質、図の意味受入、Track A（第11〜19章63問、126開閉、Python9問、Part IV監査証拠、Part V独立レビュー）を未完了として保持。次段階はPhase 3全体統合、その後Phase 4最終品質評価。


## 2026-12-09 — Step 7ブラウザー検査の一括見直し（Run #209）

図5.4診断専用Run #12（ID 48254040331、artifact 16259494764）の成功証拠とスクリーンショットを保持する。fixtureのPC/390pxで数式組版、初期・中間・最大値、曲線、選択点、スライダー、Play/Pause/Resetが成功した。ただしこれはfixture検証であり実教材の受入とは区別する。

Run #206〜#208の共通失敗原因は、Chapter 5の実ソース \sqrt{(2t^2+(9-2t)^2)/3} と、検査が要求した \sqrt{\frac{...}{3}} の文字列不一致だった。数学的に同じ式の表記差を失敗扱いした検査側の不具合である。検査コードを一括改訂し、MathJax内部タグ依存を除去。data-latexソースの数学的同値性、数式の画面可視性、動的数値、SVG曲線・選択点、操作結果を分離して確認する。slash/\frac/\dfrac/\tfrac/指数1/2の同値表記、異なる曲線の拒否、中間点の計算を含む単体テスト4件はローカルで成功。Run #209でもunit tests、Python、JavaScriptチェックが成功した。

Run #209（commit 15e0ee619b147cb58e9bf57ef3bb4509fedb2f24）は限定第1〜5章Quarto/HTML/Chromium検証から実行中。限定成功後、workflowが全56章のrender/HTML/Chromiumへ自動的に進む。失敗時は証拠を保存して停止し、原因不明または同一原因の再試行をしない。全44項目は受入記録のとおり項目単位で扱い、fixture成功を実教材の合格へ読み替えない。PR #5は未マージであり、mainへのマージ・再公開は別途承認待ち。


## 2026-12-09 通常ChatGPT移管・Run #210復旧

確認時点：release HEAD bdc7a4ba4003af7e15f057553542833cad9a23e4、main 3a3fd07ccda20582dadee103070f5ea7ee392de1、PR #5 open/mergeable、authoring HEAD 740d613ffe9191dedf442824a052c123c827d8f3。Run #209/#210は限定Quarto・HTML成功後、check_browser.py L837の AssertionError([15,15,15,15]) で失敗。L544の図5.6絶対誤差配列がブラウザー例外リスト errors を上書きした。真の例外有無は再検証。#210ログでは第1〜4章2画面合格、45解答×2画面開閉、図5.6 4組DOM数値照合、図5.4の可視式・曲線・操作検査を通過後に最終assert失敗。Run #12 fixtureの成功は別証拠として保存。全56章回帰は未実施。

復旧変更：page_errors/absolute_errorsを分離、DOM/例外/console/request失敗保存、限定/全体の証拠ディレクトリ分離。図5.4は実QMDの安定アンカーで表示・保持を検査し、独自TeXパーサーをCIから除外。数学的レビュー：誤差(t,t,9-2t)よりMAE=9/3=3、RMSE=sqrt((2t²+(9-2t)²)/3)、定義域0≤t≤3。承認式の意味を維持、動的数値と曲線の独立検算も維持。全44項目の部分証拠を更新し、未完了を合格扱いしない。Work/Codex不使用。新コミットの限定・全回帰CI結果を確認するまでマージ不可。記録のみの更新はauthoringブランチへ。Track A・Part XI/XII・移設計画を保持。


## Run #211 完了・回帰修正（2026-12-09）

- Run #211 (48299947987), commit 4fe9449d3363e26c9cb936ea7d950fe6041cf092, job 148289256540, artifact 16285247993（104341781 bytes）。限定10/10、全56章Quarto・HTML成功。全体ブラウザー72/114合格、42/114失敗（第6〜26章×2画面）。全42件は「解答・解説：」セレクターが従来形式「解答・解説」の2件を除外したため、期待7に対し5件取得。mainの成功時はコロンなしも対象。期待数・開閉検証を維持し、両形式を認識。fixtureに旧形式を追加し、56章のソースタイトル件数・番号を固定検査。
- 限定10ページで未捕捉例外・console・通信エラー0、45解答×2画面、図5.4は実教材の式表示・初期/中間/最大/Reset・Play/Pause成功。図5.6独立数値照合も成功。Run #12/#210の証拠を保持。
- 独立証明レビュー12件（authoring 5d57ad3）を保持。第3章標本平均の分散の証明で最終2行のLaTeX改行を追加し、回帰テストを追加。図4.2 PCログに数値1/3と重複ラベルの2件の重なりがあるため、重複セル内の2行の縦間隔を拡張。数学・データ・操作仕様は不変。
- 新しい技術コミットの限定/全回帰成功まではマージ不可。目視・学術受入は独立管理。Work/Codex不使用、Track A・Part XI/XII・移設計画維持。
