# Handoff Log (Batch 3: ch01/s04.tex - ch01/s05.tex)

## Agent 2 (Structure & Flow) — DONE
- `ch01/s04.tex`・`ch01/s05.tex` の全 `\subsection` に導入・接続文を追加．

## Agent 3 (Completeness) — DONE
- 不足 `\index`（`s04.tex` 5 件，`s05.tex` 12 件）と `physics` 環境（`s04.tex` 1 件，`s05.tex` 2 件）を補完．

## Agent 1 (Full — Rigor Audit) — DONE
- `ch01/s04.tex`:
  - `prop:01-func-limit-props`(2)(3) の「近傍」を「穴あき近傍」に厳密化（$c\notin D$ や $f(c)$ の値に依存しないため）．
  - `prop:01-inverse-cont` に狭義単調減少の場合も明記し，`s05.tex` の `prop:01-inv-diff` からの参照を整合化．
- `ch01/s05.tex`:
  - `thm:01-rolle`, `thm:01-mvt`, `thm:01-darboux` に仮定 $a<b$ を明示．
  - `cor:01-monotone` に「以下 $x$ は $I$ の内点を動く」を補記．
  - `prop:01-legendre`(2) 証明の超線形増大性について，区間 $[0,p]$ ではなく $[p_0,p]$ 上で平均値の定理を適用する形に厳密化．
- `FOR_AGENT_7`（証明の行間埋め対象）:
  - `s04.tex`: `prop:01-func-limit-props`(4) の Cauchy 列の収束（定理~\ref{thm:01-cauchy}）と交互列の議論の明確化；`cor:01-ivt`(2) の最高次係数 $a_n\ne 0$ での正規化と (3) の端点での等号ケース明示；`prop:01-inverse-cont` の端点ケースと狭義単調減少の補足．
  - `s05.tex`: `thm:01-lhopital` 証明の (i) で $g(y)\ne 0$ となる理由，および (ii) で $\frac{g(x)-g(y)}{g(x)}=1-\frac{g(y)}{g(x)}\to 1>0$ となる明示；`cor:01-peano` の L'Hôpital 反復適用時の仮定（片側極限 $x\to a\pm 0$ 双方と $R^{(k)}(a)=0$）の確認；`prop:01-convex`(5) の $t_n=1$ の自明ケースの明記．
