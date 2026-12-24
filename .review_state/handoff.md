## Agent 6 (Examples & Counterexamples)
- `STATUS: OK`
- 追加した反例リスト:
  - `ch02/s05.tex`: `counterexample[固有多項式と最小多項式の一致は相似を保証しない]`（$4$ 次冪零行列 $J_2(0)\oplus J_2(0)$ と $J_2(0)\oplus J_1(0)\oplus J_1(0)$ による `cor:02-similar` / `cor:02-jordan-minpoly-transpose` の反例）
  - `ch02/s06.tex`: `counterexample[中線定理を満たさないノルムは内積から誘導されない]`（$\R^2$ 上の $\ell^1$ ノルムによる `prop:02-polarization`(2) の反例）、`counterexample[無限次元では $V=U\oplus U^\perp$ が一般には成り立たない]`（$C([-1,1];\R)$ 上の $U=\{f\st f(0)=0\}$ による `thm:02-projection`(1) の有限次元仮定の反例）
- `FOR_AGENT_4`:
  - `ch02/s05.tex`: `thm:02-jordan`（または直後の例 $J_2(2)\oplus J_1(2)$）付近に Jordan 鎖 $w_k\xrightarrow{T-\lambda}\cdots\xrightarrow{T-\lambda}w_1\xrightarrow{T-\lambda}0$ を視覚化する図 `fig:02-jordan-chain` を配置すると直観的。
  - `ch02/s06.tex`: `thm:02-projection` 付近に直交射影 $P_U v$ と最良近似 $\norm{v-u}^2=\norm{v-P_U v}^2+\norm{P_U v-u}^2$ を示す幾何図 `fig:02-ortho-projection` を配置すると理解が深まる。
- `NEW_ISSUE_PROPOSAL:` なし
