## Agent 2 (Structure & Quality) - ch02/s00.tex, ch02/s01.tex, ch02/s02.tex
- STATUS: OK
- 実施内容:
  - `ch02/s00.tex`: 構成・動機付け・記号と約束は明確かつ第 2 章全体と整合しているため変更なし。
  - `ch02/s01.tex`: 座標に `\index{ざひょう@座標}` を補完し、$[v]_{\mathcal B}\defeq(a_1,\dots,a_n)^{\mathsf T}\in\K^n$ として `s00.tex` の列ベクトル規約と明示的に接続。
  - `ch02/s02.tex`: 相似に `\index{そうじ@相似}` を補完し、連立一次方程式の解の例（L234）を列ベクトル表記 $(x,y,z)^{\mathsf T}$ に統一。
- FOR_AGENT_3: `s01`（線形空間・直和・基底・次元）と `s02`（線形写像・表現行列・次元定理・商空間・掃き出し法・双対空間）の標準的事項（例：Frobenius の階数不等式・直和の普遍性や逆行列の性質など）に不足がないか確認してほしい。
- FOR_AGENT_1 / AGENT_7: `ch02/s02.tex` 定理~\ref{thm:02-matrix-props}(3) の証明（L59）で $X$ の基底 $\mathcal D=(x_1,\dots,x_l)$ が未宣言のまま $x_k$ が登場し、添字も声明文とズレている点を確認・補完してほしい。
- FOR_AGENT_5: `ch02/s02.tex` 定義「基本変形と簡約階段形」（L191-195）のインライン `(i)(ii)(iii)` と `(a)(b)(c)(d)` の箇条書き化を検討してほしい。
- NEW_ISSUE_PROPOSAL: なし
