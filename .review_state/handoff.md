## Agent 2 Summary - ch02/s00-s02
- Agent 2 (OK): `s01` 座標索引・列ベクトル表記明示、`s02` 相似索引・連立一次方程式例の列ベクトル表記統一。

## Agent 3 (Completeness) - ch02/s00-s02
- STATUS: OK
- 補完内容:
  - `ch02/s02.tex`: 後続節・命題~\ref{prop:02-dual-ext} 等で無断使用されていた逆行列と転置の基本法則（$(PQ)^{-1}=Q^{-1}P^{-1}$, $(AB)^{\mathsf T}=B^{\mathsf T}A^{\mathsf T}$, $(P^{\mathsf T})^{-1}=(P^{-1})^{\mathsf T}$ 等）を命題~\ref{prop:02-matrix-ops} として定義~\ref{def:02-invertible} の直後に補完（証明付き）。
  - `ch02/s00.tex`, `ch02/s01.tex`: 標準的事項（体・線形空間・直和・交換補題・次元公式・双対空間・掃き出し法）は過不足なく網羅されているため追加なし。
- FOR_AGENT_1: 新設の命題~\ref{prop:02-matrix-ops} および既存全定理・証明・演習の厳密性監査を実施してほしい（特に `ch02/s02.tex` 定理~\ref{thm:02-matrix-props}(3) の証明における $X$ の基底記号・添字、`ch02/s01.tex` 交換補題や `ch02/s02.tex` 掃き出し法・双対空間の証明の細部）。
- FOR_AGENT_5: `ch02/s02.tex` 定義「基本変形と簡約階段形」のインライン箇条書き整形を検討してほしい。
- NEW_ISSUE_PROPOSAL: なし
