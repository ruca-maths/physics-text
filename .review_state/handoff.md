## Agent 1 (Full)
- `STATUS: OK`
- 検証・修正結果:
  - `ch02/s05.tex`: 節冒頭に有限次元仮定（$\dim V=n\ge 1$）を明示，`definition[一般固有空間・冪零作用素]` の冪零定義を $\exists k\ge 1\ (N^k=0)$ に明確化，`cor:02-jordan-chevalley` 証明中の `\K[z]` を `\C[z]` へ統一。`thm:02-jordan` ブロック数公式および `prop:02-real-jordan` の $C=\begin{pmatrix}a&-b\\b&a\end{pmatrix}$ 符号は完全検算済み。
  - `ch02/s06.tex`: `prop:02-polarization`(3) の分極恒等式・Parseval 等式・Gram--Schmidt 係数が第 1 変数共役線形規約（記法 §3.1）と完全整合することを確認，`prop:02-cross-product` の縮約恒等式を検算済み。`thm:02-projection`(2) に $U=\{0\}$ 境界ケースを補足，`ex:02-householder` の $\det H_u=-1$ に有限次元仮定を明示。
- `FOR_AGENT_7:`
  - `ch02/s05.tex`: `lem:02-kernel-chain`, `thm:02-gen-eigen`（$T-\lambda_j$ の可逆性）, `cor:02-jordan-chevalley`（二項展開による冪零性と対角化可能かつ冪零 $\Rightarrow 0$）の行間を補完。
  - `ch02/s06.tex`: `prop:02-orthonormal`(2)(3), `cor:02-qr`（一意性の帰納ステップ）, `thm:02-projection`(1)(2) の行間を補完。
- `NEW_ISSUE_PROPOSAL:` なし
