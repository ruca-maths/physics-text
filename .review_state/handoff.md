## Agent 6 (Examples & Counterexamples)
- `STATUS: OK`
- 追加した反例リスト:
  - `ch02/s08.tex`: `counterexample[対角成分がすべて正でも正定値とは限らない]`（$A=\begin{pmatrix}1&2\\2&1\end{pmatrix}$ と Cholesky 例 $B=\begin{pmatrix}4&2\\2&5\end{pmatrix}$）
  - `ch02/s09.tex`: `counterexample[無限次元ではノルムの同値性が成り立たない]`（$C([0,1];\R)$ 上の $\norm\cdot_\infty$ vs $\norm\cdot_1$）、`counterexample[実指数写像は $\det>0$ の実行列全体への全射ではない]`（$A=\mathrm{diag}(-1,-2)$）
- `FOR_AGENT_4`:
  - `ch02/s08.tex` にはすでに完成度の高い TikZ 図 `fig:02-quadratic-forms`（楕円の主軸変換・Minkowski 光円錐）がある。
  - `ch02/s09.tex` には図がないため、`thm:02-trotter`（Lie--Trotter の積公式）または `thm:02-gelfand`（スペクトル半径と収束円板）に簡潔な TikZ 図を 1 点追加すると見通しが良くなる。
- `NEW_ISSUE_PROPOSAL:` なし
