## Agent 2–6 Summary - ch02/s00-s02
- Agent 2 (OK): `s01` 座標索引・列ベクトル表記明示、`s02` 相似索引・連立一次方程式例の列ベクトル表記統一。
- Agent 3 (OK): `s02` に逆行列と転置の基本法則（命題~\ref{prop:02-matrix-ops}）を補完。
- Agent 1 Full (OK): 全定理・証明・演習の厳密性監査完了、`thm:02-matrix-props`(3) の基底記号・証明を厳密化。
- Agent 7 (OK): `lem:02-exchange`, `prop:02-subspace-dim`(4), `cor:02-inj-surj` 後半, `ex:02-s2-rank` 略解の行間を補完。
- Agent 6 (OK): `s02` に反例~\ref{cex:02-matrix-noncomm}（行列積の非可換性と零因子）を追加。

## Agent 4 (Figures & TikZ) - ch02/s00-s02
- STATUS: OK
- 追加図:
  - `ch02/s02.tex`: 定理~\ref{thm:02-iso}（準同型定理）の直後に可換図式 `fig:02-first-iso`（$V \to V/\ker T \xrightarrow{\sim} \im T \hookrightarrow W$）を標準 `[>=Latex]` TikZ で追加。
- FOR_AGENT_5: `ch02/s02.tex` 定義「基本変形と簡約階段形」（L227-231 付近）のインライン `(i)(ii)(iii)` および `(a)(b)(c)(d)` を構造化・箇条書き整形してほしい。
- NEW_ISSUE_PROPOSAL: なし
