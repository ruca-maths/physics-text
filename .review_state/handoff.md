## Agent 2–1 Summary - ch02/s00-s02
- Agent 2 (OK): `s01` 座標索引・列ベクトル表記明示、`s02` 相似索引・連立一次方程式例の列ベクトル表記統一。
- Agent 3 (OK): `s02` に逆行列と転置の基本法則（命題~\ref{prop:02-matrix-ops}）を補完。
- Agent 1 Full (OK): 全定理・証明・演習の厳密性監査完了、`thm:02-matrix-props`(3) の基底記号 $\mathcal D=(x_1,\dots,x_l)$ と証明を厳密化。

## Agent 7 (Proof Gaps) - ch02/s00-s02
- STATUS: OK
- 補完箇所:
  - `ch02/s01.tex` 補題~\ref{lem:02-exchange}: $m=0$ の自明ケースと、先頭に $u_k$ を置いたとき $u_1,\dots,u_k$ が除かれない理由、$m>n$ での矛盾の導出を明文化。
  - `ch02/s01.tex` 命題~\ref{prop:02-subspace-dim}(4): 直和分解と基底の一意表示から定理~\ref{thm:02-dimension}(5) を介して $\dim V=\sum_j\dim U_j$ を導出。
  - `ch02/s02.tex` 系~\ref{cor:02-inj-surj} 後半: $AB=I \Rightarrow (Bx=0 \Rightarrow x=0)$ からの単射性・$B^{-1}$ 存在・$BA=I$ を明示。
  - `ch02/s02.tex` 演習~\ref{ex:02-s2-rank} 略解: $A|_{\im B}$ への次元定理適用と $\ker(A|_{\im B})=\ker A\cap\im B\subset\ker A$ からの Sylvester 階数不等式の導出を明示。
- FOR_AGENT_6: `s01`・`s02` の具体例・反例（例：`s02` の行列の積の非可換性や零因子・非可逆行列の具体例、あるいは商空間・双対空間の具体例）に効果的な追加があるか確認してほしい。
- FOR_AGENT_5: `ch02/s02.tex` 定義「基本変形と簡約階段形」のインライン箇条書き整形を検討してほしい。
- NEW_ISSUE_PROPOSAL: なし
