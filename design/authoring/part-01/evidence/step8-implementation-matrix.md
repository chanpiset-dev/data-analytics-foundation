# Phase B Step 8 — implementation acceptance ledger (pre-CI)

Approved manuscript: 94f36278cdfcfc9c88bd32b81500200f52e69594; CI baseline c57ac3c01e4a97ef0d2eaadaa9783f32ea11960e; previously published main aa01043d87a4c42b48fabf14b164952e2baf6b1d / Run 213. Keep the 44-row Step 7 ledger and 12-proof review. All rows below are traceability, not a claim of acceptance. Source implementation contains five chapters, 12 proof callouts, 45 answer callouts, 17 Python cells and 26 figure anchors; chapter headings and Python cell sources compared to approved manuscript. Current output labels/units synchronized. Full CI and visual acceptance pending.

| ID | Item | Scope | Manuscript evidence | Implementation acceptance required |
|---|---|---|---|---|
| U01 | 章タイトル／目次 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U02 | 節番号・階層・アンカー | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U03 | 図1.3の縦軸 | 第1章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U04 | 凡例・余白 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U05 | 定義・命題の枠 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U06 | 証明の折り畳み | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U07 | 図キャプション | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U08 | 観測列の数学表記 | 第1章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U09 | 図1.3の要否 | 第1章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U10 | 英語併記 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U11 | 複数行数式 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U12 | 図2.2記号 | 第2章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U13 | 図2.3選択点 | 第2章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U14 | 図2.3再生操作 | 第2章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U15 | 図2.5サイズ | 第2章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U16 | 図3.5サイズ | 第3章 | 既存要件保持／章別・共通仕様に明記 | U37実表示、実装後確認 |
| U17 | 冒頭の問い形式 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U18 | 抽出法比較 | 第4章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U19 | 図5.2の単位 | 第5章 | 無次元同一座標系・本文仕様更新 | U41/U43新仕様、実装後確認 |
| U20 | 連続曲線の点 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U21 | 指標の定義と解釈 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U22 | 図5.3実績・予測 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U23 | 図5.4操作 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U24 | 図5.4の必要性 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U25 | 図5.4数式表示 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U26 | 図5.5損失比較 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U27 | 図5.6商品比較 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U28 | 文章の情報密度 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U29 | 全図番号・相互参照 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U30 | 等号の整列位置 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U31 | 5.1の導入順 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U32 | 章見出し・概念順 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I01 | 図1.1曲線と観測 | 第1章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I02 | 2.3/3.4/4.5連動 | 第2・3・4・5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I03 | 5.6元データ再計算 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I04 | 棒の接続線 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I05 | 系列の描画種別 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I06 | 凡例の重なり | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I07 | 軸目盛り | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I08 | Python出力の単位 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I09 | 図固有キャプション | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I10 | 図4.2重複所属 | 第4章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I11 | 図3.1/4.3データ・重み | 第3・4章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| I12 | フローチャート領域 | 共通・全5章 | 既存要件保持／章別・共通仕様に明記 | 旧証拠保持・新仕様と回帰確認、実装後確認 |
| U33 | 図1.2、01-analysis.qmd Mermaid | 第1章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U34 | 3.1 仮説定義、03-hypothesis.qmd L7–11 | 共通・全5章 | 本文・構成・表記を改訂 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U35 | 第1章冒頭、01-analysis.qmd L3–11 | 第1章 | 本文・構成・表記を改訂 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U36 | 図3.4、data-figure 3.4 variance | 第3章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U37 | 図3.5 Mermaid | 第3章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U38 | 第1章の章題・冒頭節 | 第1章 | 本文・構成・表記を改訂 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U39 | 図4.1 Mermaid | 第4章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U40 | 公開図4.6、内部data-figure 4.5 / fig-ch4-4-5 | 第4章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U41 | 図5.2 | 第5章 | 無次元同一座標系・本文仕様更新 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U42 | 5.3 Python直後、05-metrics.qmd L109 | 共通・全5章 | 本文・構成・表記を改訂 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U43 | 図5.2 | 第5章 | 無次元同一座標系・本文仕様更新 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U44 | 図5.5 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U45 | 5.7 非対称な誤りと分類指標 | 第5章 | 本文・構成・表記を改訂 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U46 | 5.7 Accuracy/Precision/Recall | 第5章 | 本文・構成・表記を改訂 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U47 | 図5.7 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| U48 | 図2.1 | 第2章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| I13 | 図2.1は目的を成功率・時間の2指標へ分解すると本文L24に記す一方、JS configs 2.1 と flow() は縦の逐次4ノード。二指標の並列関係が弱い | 第2章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| I14 | JS render() L70は常に初期SVGをappendし、複数panelを生成する4.4/5.2/5.3/5.5/5.6で未使用SVGが残る。5.4はsvg.remove()済み | 第4・5章／共通 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| I15 | 図5.7のviewBox 680×330に対し表はx180〜480。予測見出しx390は表中心330と不一致、列見出しx235/390とセル中心252.5/407.5も不一致 | 第5章 | 既存要件保持／章別・共通仕様に明記 | 改訂後に個別技術・目視・意味確認、実装後確認 |
| I16 | 第1章の章題と1.1が同一、冒頭の概説と後段の定義が重複気味。定義位置を見直す教育的根拠あり | 第1章 | 本文・構成・表記を改訂 | 改訂後に個別技術・目視・意味確認、実装後確認 |

## Technical gate
One initial full scope is required because workflow and shared test infrastructure change. Full browser runs are partitioned: homepage + Part I 12 pairs, remaining 102 pairs, no overlap. Remaining pairs run only after Part I passes. Preserve all source, render, Python, browser and publication gates. Future localized edits use the conservative Git-diff classifier. No changes to global stylesheet, other chapters, Track A or Parts XI/XII. Source-level review is not a substitute for independently viewing rendered figures. CI and publication remain pending. Initial full main push may repeat full gate because the new infrastructure is changed; do not bypass it without trustworthy exact-artifact proof. Record actual times and follow-up efficiency based on measurements.

## Decisions and risk
Part I CSS is injected only by its renderer; Mermaid sizes overridden by stable figure anchors. No global asset modification. Figure 4.1 reverses the inference arrow; figure 5.7 is placed under the confusion matrix subsection, rather than after the metric formula. Mermaid spacing and matrix dimensions are design targets to be verified from actual browser evidence. Existing one-time CI scope policy retained. New test expectations for 5.2 replace two panels with two series of 81 points on one axis; independent grid and loss formulas checked. All four parameter scans are tested; selected markers and Pause/Reset retained. Unused SVG detection added. Screenshot capture is evidence only, not automatic visual acceptance.
