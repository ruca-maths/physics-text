# latexmk の設定: `latexmk main` で LuaLaTeX → biber → upmendex（索引）→ LuaLaTeX を必要な回数だけ回す
$pdf_mode = 4;
$lualatex = 'lualatex -interaction=nonstopmode -file-line-error %O %S';
$makeindex = 'upmendex -s index.ist %O -o %D %S';
$bibtex_use = 2;
