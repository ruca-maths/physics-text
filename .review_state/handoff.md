## Agent 2 (Structure)
- `STATUS: OK`
- 構成・導入文整備: `ch02/s03.tex`（置換と符号・行列式の性質・ブロック公式前）および `ch02/s04.tex`（多項式環・代数学の基本定理・特性多項式・Gershgorin前）に動機づけ・接続文を追加。
- `FOR_AGENT_3:` 索引漏れ・物理的意味づけ・重複度関係の補完。

## Agent 3 (Completeness)
- `STATUS: OK`
- 補完内容:
  - `ch02/s03.tex`: `\index` 追加（符号・余因子展開・Cramer の公式・余因子行列・Vandermonde 行列式），`remark[相似不変性]` 追加（`thm:02-det-props` 直後），`physics[体積保存・空間反転・Pauli の排他原理]` 追加。
  - `ch02/s04.tex`: `\index` 追加（固有値・不変部分空間・Cayley--Hamilton の定理・対角化可能），`remark[幾何的重複度と代数的重複度の不等式]` 追加（`def:02-charpoly` 直後），`physics[基準振動と可換観測量の同時測定]` 追加（`thm:02-commuting` 直後）。
  - `\LNeedRef` 箇所: なし。
- `FOR_AGENT_1:`
  - `ch02/s03.tex`: 新設 `remark[相似不変性]` の `\GL_n(\K)` 記法（`s02.tex` 等での既出・`preamble.tex` 整合確認）および `thm:02-det-props` の $n=1$ 退化ケースや `def:02-alternating` の有限次元仮定を確認。
  - `ch02/s04.tex`: `thm:02-eigen-exists`・`def:02-minpoly`・`thm:02-upper-tri`・`thm:02-cayley-hamilton`・`thm:02-diagonalizable`・`thm:02-commuting` における有限次元仮定の明示漏れを確認。新設 `remark[幾何的重複度と代数的重複度の不等式]` の $\K=\C$ 仮定（代数的重複度の定義域）を確認。
  - `ch02/s04.tex`: `ex:02-s4-minpoly` と本文 `example[特性多項式と最小多項式の対比]` が同一行列（Agent 6 での調整候補）。
- `CROSS_CHAPTER_NOTE:` なし
