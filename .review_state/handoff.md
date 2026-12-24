# Handoff Log (Batch 16: ch03/s05.tex, ch03/s06.tex)

- **対象ファイル**: `ch03/s05.tex`（§3.5 積分記号下の微分と線積分），`ch03/s06.tex`（§3.6 $\R^n$ の Riemann 積分と Fubini の定理）
- **ブランチ**: `auto-review/pipeline`
- **参照資料**: `/working_dir/c_b84ef83ef24436cc/downloads/ch03_syllabus.md`, `/working_dir/c_b84ef83ef24436cc/downloads/notation_and_conventions.md`

### Agent 2（構成・記述品質）
- `STATUS: OK`
- 実施内容:
  - `ch03/s05.tex`: 節冒頭導入文を本文（$\R^n$ の曲線と $\R^3$ の Frenet--Serret）に合わせて修正．§3.5.1・§3.5.2 冒頭，および `thm:03-poincare`・`prop:03-homotopy-line` 直前に遷移・動機づけ文（各1〜2文）を追加．日本語文中の半角カンマ（5箇所）を全角「，」に統一．
  - `ch03/s06.tex`: §3.6.2・§3.6.3 冒頭に導入・遷移文（各1〜2文）を追加．§3.6.3 内で `prop:03-int-mvt-rn`（コンパクト集合）を `prop:03-improper-rn`（開集合上の広義積分）の前へ移動．演習を小節順序に合わせ `ex:03-s6-cantor` → `ex:03-s6-order` → `ex:03-s6-ball-volume` に並べ替え．
  - 既存 `\label{...}` はすべて保持．
- `FOR_AGENT_3:`
  - `ch03/s05.tex` (`thm:03-poincare` 付近): シラバスの「凸領域・星形領域の場合」および「保存力とポテンシャルの存在（物理的解釈）」への言及が薄い（現在は点 $0$ 中心の星形開集合のみ）．一般の星形中心 $x_0$ や凸領域が星形になる旨の注意・`physics` 環境の補完を検討．
  - `ch03/s06.tex` (`prop:03-improper-rn` L160付近): `\S\ref{sec:03-7}`・`thm:03-cov-jordan` への前方参照あり（規約 §1.2 上は後続節へ分離が望ましい）．また `ex:03-s6-ball-volume` 解答内の `cor:03-linear-jordan` も前方参照（直接証明は記載済み）．
- `FOR_AGENT_1 / AGENT_7:`
  - `ch03/s05.tex` `prop:03-homotopy-line`: 証明中の Schwarz の定理適用と `I'(s)` における積分記号下の微分の仮定（$H$ の $C^2$ 級・$F$ の $C^1$ 級）の確認を推奨．
- `NEW_ISSUE_PROPOSAL:`
  - `ch03/s06.tex` の `prop:03-improper-rn` (2) 末尾の変数変換公式を `ch03/s07.tex` の `thm:03-cov-jordan` 直後へ移す構成調整の検討（`s07.tex` は本バッチ外のため未編集）．

### Agent 3（不足内容の確認・補完）
- `STATUS: OK`
- 実施内容:
  - `ch03/s05.tex`: `thm:03-poincare` に索引 `\index{Poincaréのほだい@Poincar\'e の補題}` を追加し，直後に一般の星形中心 $x_0$ と凸開集合（注意~\ref{rem:03-convex-star-path} 参照）に関する注意 `rem:03-poincare-general-star` を補完．また `ex:03-winding` 直後に保存力・仕事・ポテンシャルと de Rham コホモロジー（\chref{ch:18}, \chref{ch:20}）の接続をまとめた `physics` 環境（索引語：仕事・保存力・ポテンシャル）を追加．
  - `ch03/s06.tex`: `thm:03-lebesgue-criterion`・`thm:03-fubini` に索引語を追加．`prop:03-improper-rn` の前方参照（`\S\ref{sec:03-7}`, `thm:03-cov-jordan`）および `ex:03-s6-ball-volume` の `cor:03-linear-jordan` がいずれも実在ラベルかつ非循環であることを確認し，`prop:03-improper-rn` 証明内で `thm:03-cov-jordan` が本命題に依存しない旨を明記（`ch03/s07.tex:257` が `prop:03-improper-rn(2)` を参照しているため本文は保持）．
  - 新規 `\LNeedRef` 箇所: なし（既存 `\label` はすべて保持）．
- `FOR_AGENT_1:`
  - 新規追加した `rem:03-poincare-general-star` の平行移動帰着式 $\varphi(x)=\int_0^1 F(x_0+t(x-x_0))\cdot(x-x_0)\,\dd t$ と `physics` 環境の符号規約（$F=-\nabla V$, $\varphi=-V$）の厳密性確認を推奨．
- `CROSS_CHAPTER_NOTE:`
  - `ch03/s06.tex` `prop:03-improper-rn` (2) 末尾の変数変換公式を `ch03/s07.tex` へ移す場合は `ch03/s07.tex:257` の参照も同時更新が必要．

