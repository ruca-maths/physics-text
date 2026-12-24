## Agent 3 (Completeness)
- `STATUS: OK`
- 補完内容:
  - `ch02/s05.tex`: `\index` 追加（Jordan 標準形・Jordan 基底・Jordan 分解），`physics[臨界減衰・永年項と例外点]` 追加。
  - `ch02/s06.tex`: `\index` 追加（Cauchy--Schwarz の不等式・三角不等式・中線定理・分極恒等式・Bessel の不等式・Parseval の等式・Gram--Schmidt の直交化・QR 分解・直交射影・Riesz の表現定理），`physics[量子状態の確率振幅・射影測定と Dirac 記法]` 追加。
  - `\LNeedRef` 箇所: なし。
- `FOR_AGENT_1:`
  - `ch02/s05.tex`: 全般の有限次元仮定（`definition[一般固有空間・冪零作用素]`, `thm:02-gen-eigen`, `thm:02-jordan`, `cor:02-jordan-chevalley`），`cor:02-jordan-chevalley` 証明中の `\K[z]`（本節は $\K=\C$ なので `\C[z]` が自然），および `thm:02-jordan` の $k=0$ 規約（`dim ker (T-\lambda)^0 = 0`）を確認。
  - `ch02/s06.tex`: `prop:02-polarization`(3) の分極恒等式の符号（第 1 変数共役線形規約と完全整合するか要検算！），`thm:02-projection`(2) の $U=\{0\}$ 境界ケース，`ex:02-householder` の $\det H_u=-1$ の有限次元仮定を確認。
- `CROSS_CHAPTER_NOTE:` なし
