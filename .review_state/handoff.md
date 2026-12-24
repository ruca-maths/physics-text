## Agent 6 (Examples & Counterexamples)
- `STATUS: OK`
- 追加した反例リスト（`ch02/s07.tex`）:
  - `counterexample[対角化可能だが正規でない行列は正規直交固有基底をもたない]`（$A=\begin{pmatrix}1&1\\0&2\end{pmatrix}$ による `thm:02-spectral` の正規性・自己共役性仮定の反例）
  - `counterexample[非可逆作用素の極分解におけるユニタリ因子の一意性の破れ]`（$T=\begin{pmatrix}1&0\\0&0\end{pmatrix}$ による `thm:02-svd`(3) の可逆性仮定の反例）
- `FOR_AGENT_4`:
  - `ch02/s07.tex` にはすでに特異値分解・極分解の完成度の高い TikZ 図 `fig:02-svd` が配置されている。`def:02-operator-types` / `remark[作用素クラスの包含関係と実空間の反例]` 付近に作用素クラスの包含関係図（一般の作用素 $\supset$ 正規 $\supset$ 自己共役・ユニタリ；正・直交射影）を追加するか、既存 `fig:02-svd` の構文・見やすさを確認してください。
- `NEW_ISSUE_PROPOSAL:` なし
