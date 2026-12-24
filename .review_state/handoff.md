## Agent 7（証明の行間埋め）
- STATUS: OK
- 実施内容: `prop:01-limits`(2), `thm:01-e`(3), `thm:01-completeness`(d)$\Rightarrow$(e), `thm:01-stolz`, `thm:01-leibniz`, `thm:01-cauchy-product` の証明行間を補完。

## Agent 6（具体例・反例作成）
- STATUS: OK
- 追加した例・反例:
  - `ch01/s02.tex`: `cex:01-nested-intervals`（区間縮小法における有界閉区間の仮定の必要性を示す開区間 $(0,1/n)$ と非有界閉区間 $[n,\infty)$ の反例）。
  - `ch01/s03.tex`: 比判定法・根判定法の例 (4)（根判定法が比判定法より真に強い例）、および `cex:01-leibniz-nonmonotone`（Leibniz の判定法で単調非増加性を外すと発散する反例）。
- FOR_AGENT_4:
  - `ch01/s03.tex`: `thm:01-leibniz`（交代級数の部分和が $s_1\le s_3\le\cdots\le s\le\cdots\le s_2\le s_0$ と交互に狭まり誤差 $|s-s_n|\le b_{n+1}$ で押さえられる様子）を図示すると、単調性と収束の仕組みが一目で理解できる。
