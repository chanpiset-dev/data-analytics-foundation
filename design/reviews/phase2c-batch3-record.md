# Phase 2C Batch 3 — 第20〜26章と全体ロードマップ

## 開始点

- 開始main: `02860589822e09b12a2100be0bb3a37171ca3b7b`（ユーザー指定のRun #175後チェックポイント）。
- 教材コミット: `92ee8a44b09c593968db92e97d0ea0c77afb1a23`（Run #175成功を起点に継続）。
- レビュー枝: `review/reader-feedback`、head `2f68bfc9a461ac984a5c39a8c0a0218a53ab0ccb`。mainとレビュー枝を取得し、レビュー001〜011、受入表、crosswalk、RECOVERY_PROMPTを確認。review_006はmain側の新しい追記を保持。

## 実装

- 第20章：有効期間とデータ利用可能時刻を両方使う履歴属性のas-of結合を定式化。候補0件・重複を別の品質問題として扱う。
- 第21章：返品率の全体値が群別率の販売数加重平均となる導出、SQLで分子・分母を保持する具体例を追加。
- 第22章：欠品販売が潜在需要を右打切りにする定義・表・図・解釈を追加。
- 第23章：標準化距離を元の特徴量の重み付き距離として展開し、価格・販売個数の計算例と訓練側のみの尺度推定を接続。
- 第24章：群別差が正でも全体差が逆転する具体データを、率・分母・共通重み標準化・図で一貫させた。
- 第25章：同じ10%でも標本分母によって区間幅が異なることをWilson区間とPython図で示した。
- 第26章：再実行で二重計上される方式と、イベントIDによる冪等方式を $T(T(S))=T(S)$ で定義し、数値・Pythonで比較。
- トップページ：review_010に従いPart I〜Xの問いを主表示するリンクカード、Part XからPart Iに戻る循環、Part XI/XIIの予定表示を追加。章間ガイド・依存関係・目的別順序は保持し、古い「初期原稿」文言と暫定Part VIII〜X説明を削除。
- 共通CSSにPC2列・モバイル1列カード表示を追加。ソース・レンダリング・Chromium検査に12カード、10リンク、循環説明、Part XI/XII区分、対象ページ到達、カード内横溢れと列数の検査を追加。品質ゲートは弱めていない。

## ローカル検証（CI前）

| 検証 | 結果 | 範囲と限界 |
|---|---|---|
| Python unit tests | 6/6成功 | 問い導入・ロードマップリンク・既存数式構造を検査。 |
| 新規掲載Python | 7/7セル成功 | 第20〜26章で章ごとに独立実行。期待数値をassert照合。SQL例はSQLite。 |
| JavaScript構文 | 成功 | `assets/concept-labs.js`。今回JSソース変更なし。 |
| テストPython構文 | 成功 | `check_rendered.py`, `check_browser.py`をpy_compile。 |
| 差分検査 | 成功 | `git diff --check`。 |
| Quarto / rendered HTML / Chromium | 未実施 | この環境にQuartoがない。追加したゲートはGitHub Actionsで実行する。 |
| GitHub CI / Pages | 未実施 | ソースコミット後のActions結果待ち。 |
| 公開画面 | 未実施 | PC・390px自動検査の後にロードマップを人手確認する。 |

ローカルにはNoto CJKがなく日本語Matplotlibラベルの警告が出た。Actions workflowは既存どおり`fonts-noto-cjk`を導入する。警告を抑制したり品質ゲートを弱めたりしていない。

## 受入境界・残存課題

- review_010 010-01/02はソース実装済み、Quarto・HTML・ブラウザ・公開画面待ち。010-03もレスポンシブCSSと検査を実装したが、CI・PC/モバイル実画面受入待ち。
- 第20〜26章は実質的な追記と追加セル検証済みだが、数式・日本語・描画の独立学術受入、Quarto出力、公開画面は未完了。
- 第27〜56章の本格展開は継続。review_008/011等の全章指摘は個別に未完了を管理し、今回のバッチで完了扱いしない。
- Track Aを保持：第11〜19章の63問個別受入、126件のブラウザ開閉、Python9問の独立照合、Part IV監査証拠照合、Part V独立学術レビュー等は未完了。
- Phase 3統合とPhase 4最終品質評価は維持。全体完成度の点数は未認定。

## 優先表示・内容修正の追加

第36章は動的ステータスの数式を更新後もMathJaxで再描画し、数式から値が追えるようにした。曲線領域の横軸・縦軸に、現在の描画変換を用いた5個ずつの数値目盛りを生成し、ブラウザ検査にティックの端点とSVG座標の一致を追加。ページ内scriptのNode構文検査を実施したが、Chromium/公開操作はCI待ち。

第38章では $200{,}001$ 個の差分から隣接ペア $200{,}000$ 組を得るよう乱数生成数を修正し、コードassertと出力の説明を一致させた。Python実行出力は理論−0.500、標本−0.501。

第42章では命題タイトルの曖昧さと未組版の閾値式・証明を改め、費用と校正確率の条件を宣言してaligned導出を記載。第56章では最終テスト上で選択済み回帰と季節ナイーブのMAEを比較し、校正8週から作った区間のテスト被覆率と平均幅を式・コード・図・表・解釈で示す。seed 2026の再実行結果は回帰MAE 4.12個/週、季節ナイーブ8.62個/週、テスト被覆8/8週（100%）、平均区間幅15.60個。8週の被覆は保証でないと説明した。

拡張したローカル証拠：unit tests 7/7、Part IV 7章・全Pythonセル35件、第36章3セル、第38章3セル、第42章2セル、第56章2セルを実行。日本語フォント警告はローカルにNoto CJKがない第22章に記録された。CIでQuarto/HTML/Chromium/Pagesを確認する。

## Run #176 の失敗と修正

教材コミット `eaeeda7edd00c33cc9ddd6a952c8cacd6a376f10` のActions Run #176（ID `47776048324`）はPython unit tests 7/7、JavaScript構文検査、Noto CJK導入、全58文書のQuarto renderが成功。HTML検査は第22章の新規図でNoto Sans CJK JP未指定のためグリフ警告を検出して失敗した。Chromium・Pagesは実行されていない。HTML検査を弱めず、第22章の新規描画セルへ明示フォント設定を追加した。次のRunで再検証する。

## Batch 3追加 — Part VII（第41〜44章）

第41章は命題名を明確化し、増加需要の時間・無作為holdoutを比較。第42章はベース率によるPPV、第43章はsplit conformalの順位導出・周辺保証・限界、第44章は重み集中ESSを追加。Python 12/12セル成功、unit tests 10/10。CI/公開検証待ち。


### Run #178/179 の確認

Run #178はPython tests、JS、Quarto render、HTML検査成功後にChromium検査で停止。ロードマップ12カード/10リンク/2予定PartのDOM assertionがPC・390px双方で失敗し、Pagesはskipped。Run #179（commit `f1ae0d1a3ba2f0ff491544a02179b44a7c2ad6e7`）では、Python/JS工程成功後にQuartoを通過し、Chromium検査を実行中（確認時点）。`tests/check_browser.py`へページ全体と`#quarto-document-content`内の件数をエラーに含める診断を追加し、合格条件は変えていない。


## Batch 3追加 — Part IX（第49〜52章）

意思決定・資源配分・モンテカルロ・在庫問題を章固有に深化。第49章は非対称費用の期待値から閾値$p=C_{FP}/(C_{FP}+C_{FN})$を解き、2行動の費用直線と例を提示。第50章は既存例と一致しなかったSVGを修正し、双対価格$(1,1)$を主問題利益9と右辺摂動で照合。第51章は$p=.30,n=100$の標本平均の正規近似密度を数式からSVG座標へ変換。第52章は需要CDFと費用臨界比率$5/6$の交点を図示。確認・発展問題を章固有へ置き換え、残るプレーンな数学記号をこの4章でLaTeX化。

検証：第49〜52章Python10/10セル独立実行、全4 SVGのXML/title/aria-label検査、unit tests 11/11、差分空白検査が成功。Quarto/HTML/Chromium/公開検証は後続CI待ち。第49〜52章の独立学術受入は未完了。


### Run #180 診断結果と修正

Run #180（commit `20629c02bbe6beea5a711bdc6ae79b9f410cf910`）はPython tests、JavaScript構文、全Quarto render、生成HTML検査に成功。Chromiumでは1440px・390pxの両方で外側`.whole-book-roadmap`は存在した一方、`.roadmap-card`・Partリンク・予定Partの件数が0となり失敗した。CIの受入条件は維持する。原因をraw HTML内の4スペース字下げと特定し、カード行をMarkdownコードブロックに誤認させないよう字下げを除去、source testにも退行検査を追加。Run #180はPagesデプロイ未実施。修正版のQuarto/HTML/Chromium/Pages結果待ち。

Run #181（Part IX教材変更 `5020319`）が実行中に、Run #182（ロードマップ修正 `8d66189`）がActionsの直列実行待ちになった。Run #181は旧ロードマップDOMを含み、Run #182が新しい字下げ修正の受入対象となる。結果・デプロイ・公開画面は未確認。

### Run #181〜184の回復状態

Run #181（Part IX commit `5020319`）は旧ロードマップを含むビルドを実行中。Run #182（`8d66189`）と#183（`707955d`）は後続pushにより直列実行キューでcancelledになり、成功扱いしない。#707955dのtreeが8d66189のロードマップ修正を含まないことを検出し、mainを親とするfast-forward commit `5ad27b2`で修正を再適用した。現在のRun #184は#181終了待ち。main上のindex.qmd/test_source_math.pyは修正版を保持し、ローカルtests 11/11。公開検証はRun #184以降。

### 第49章の科学的可視化修正

SVGの表示座標を関数値と照合し、青の通常発注線と橙の緊急発注線が各凡例と逆になっていたため修正。青線は$(0,0)$から$(1,60)$、橙線は$(0,12)$から$(1,0)$、交点は$p=1/6$・費用10に整合。本文に$60p$と$12(1-p)$および$p\in[0,1]$を図の直前に示し、unit testへ期待線・色・凡例の検査を追加。unit tests 11/11成功。Quarto/Chromium/Pagesは次Run待ち。


### Run #185後のリンク検査修正

Run #185はPython/JS/Quarto/HTMLに成功し、Chromiumのカード12件・リンク10件・予定Part2件も通過した。リンク先要求のテストが絶対localhost URLへbaseを二重付与して404を起こしたため失敗。絶対localhost URLを直接要求し、Pages base URLはローカル出力先に写像し、相対URLはbaseへ解決するコードへ改修。未知hostは拒否する。ページ/リンク受入条件は維持。source test追加。修正コミット後のCI・公開検証待ち。


### Run #186 — Build・Chromium・Pages

Run #186（commit `67a3587`）Build/Deploy成功。unit tests 12/12、JS、Quarto、HTML、全章Chromiumを通過。ホームの12カード・10リンク・予定2Part、desktop 1440px/mobile 390pxの配置とリンクHTTP応答を確認。Pages artifact uploadとdeploy job成功。独立公開HTML取得はweb toolがURLアクセスを拒否したため行えず、視覚確認未完了として記録する。Run #185のリンク取得エラーはbrowser test内で絶対URLを二重に連結していたバグで、hrefを正しく解決する修正で解消。
