## Agent 2（構成・記述品質）
- STATUS: OK
- 実施内容:
  - `ch01/s02.tex`: 各小節（重要な極限、単調収束定理と Napier の数、部分列と Bolzano--Weierstrass、上極限と下極限、Stolz--Cesàro）冒頭に動機づけ・接続文（1〜2文）を整備。
  - `ch01/s03.tex`: 各小節（正項級数の判定法、交代級数と Abel の変形、級数の並べ替え、二重級数と Cauchy 積）冒頭に接続文を整備し、二重級数と Cauchy 積の間に挟まっていた `rem:01-asymptotic-series` を小節末尾（演習直前）へ移動して流れを整理。

## Agent 3（不足内容の確認・補完）
- STATUS: OK
- 実施内容:
  - `ch01/s02.tex`: 主要定理・概念（はさみうちの原理、単調収束定理、Napier の数、Bolzano--Weierstrass の定理、Cauchy の収束判定法、Cauchy 完備性、区間縮小法、Stolz--Cesàro の定理、Cesàro 平均）の `\index` 登録を補完。`thm:01-cauchy` 後に `physics` 環境を追加し、`prop:01-limsup` 後に非有界列の上極限・下極限に関する注意（`rem:01-limsup-unbounded`）を追加。
  - `ch01/s03.tex`: 主要判定法・定理（比較判定法、極限比較判定法、Cauchy の凝集判定法、比・根判定法、Leibniz の判定法、交代級数、Abel の総和公式、Dirichlet・Abel の判定法、Riemann の再配列定理、Cauchy 積）の `\index` 登録を補完。`rem:01-asymptotic-series` で未定義の Landau 記法 $o(g^N)$ を明示的極限式＋\S 1.4 参照注記に改め、末尾に格子和・漸近展開の `physics` 環境を追加。
- FOR_AGENT_1: 新規追加した `rem:01-limsup-unbounded` および `rem:01-asymptotic-series` の極限表記・両節の `physics` 環境の厳密性を確認されたい。
