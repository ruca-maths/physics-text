#!/usr/bin/env python3
"""サイト（index.html・ai/・send/）を main.tex と PDF から作り直す。

使い方（リポジトリの一番上で）:  python3 .github/site/build_site.py
  - 章・節・定理の番号は main.tex から \\input をたどって数える（PDF に印刷される番号と同じ）。
  - ページ番号は physics-text.pdf のしおりから取る（pypdf があるときだけ）。
  - 文章を直すときは .github/site/*.html を編集してから、このスクリプトを動かす。
"""
import datetime, html, json, os, pathlib, re, shutil, subprocess, sys, unicodedata, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
ROOT = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE.parents[1]
OUT = pathlib.Path(sys.argv[2]).resolve() if len(sys.argv) > 2 else ROOT
SITE = "https://ruca-maths.github.io/physics-text"
REPO = "https://github.com/ruca-maths/physics-text"
BRANCH = "ruca-logic"
RAW = f"https://raw.githubusercontent.com/ruca-maths/physics-text/{BRANCH}"

KIND = dict(theorem="定理", lemma="補題", proposition="命題", corollary="系", axiom="公理",
            hypothesis="仮説", problem="未解決問題", definition="定義", example="例",
            counterexample="反例", exercise="演習", remark="注意")
TOKEN = re.compile(
    r"\\input\{(?P<input>[^}]+)\}"
    r"|\\begin\{(?P<env>" + "|".join(KIND) + r")\}"
    r"|\\(?P<head>chapter|section|subsection|part)(?P<star>\*?)(?=[\[{])"
    r"|\\(?P<mode>appendix|mainmatter|backmatter)\b"
    r"|\\setcounter\{chapter\}\{(?P<setch>-?\d+)\}"
    r"|\\renewcommand\{\\thepart\}\{(?P<thepart>[^}]*(?:\{part\})?)\}"
    r"|\\setcounter\{part\}\{(?P<setpart>-?\d+)\}")


def strip(text):
    """コメントと、PDF に印刷されない solution を、行数を変えずに消す。"""
    text = re.sub(r"(?<!\\)((?:\\\\)*)%[^\n]*", r"\1", text)
    return re.sub(r"\\begin\{solution\}.*?\\end\{solution\}",
                  lambda m: "\n" * m.group().count("\n"), text, flags=re.S)


def group(text, i, op="{", cl="}"):
    """text[i] の開き括弧に対応する閉じ括弧までの中身と、その次の位置。"""
    depth, j = 0, i
    while j < len(text):
        c = text[j]
        if c == "\\":
            j += 2
            continue
        if op == "[" and c == "{":
            _, j = group(text, j)
            continue
        if c == op:
            depth += 1
        elif c == cl:
            depth -= 1
            if depth == 0:
                return text[i + 1:j], j + 1
        j += 1
    return "", i + 1


GREEK = dict(alpha="α", beta="β", gamma="γ", Gamma="Γ", theta="θ", lambda_="λ", sigma="σ", pi="π", phi="φ",
             varphi="φ", psi="ψ", omega="ω", Delta="Δ", infty="∞", times="×", to="→", dagger="†", nabla="∇")


ACCENT = {"'": "\u0301", "`": "\u0300", "^": "\u0302", '"': "\u0308", "~": "\u0303"}


def plain(t):
    """見出しの TeX を読める文字列にする。"""
    t = texorpdf(t)
    t = re.sub(r"\\(['`^\"~])\{?([A-Za-z])\}?",
               lambda m: unicodedata.normalize("NFC", m.group(2) + ACCENT[m.group(1)]), t)
    t = re.sub(r"\\(label|index|footnote)\{[^}]*\}", "", t)
    t = re.sub(r"\\cite(\[[^\]]*\])?\{([^}]*)\}", r"[\2]", t)
    t = re.sub(r"\\(chref|S?ref|eqref|partref|appref)\{([^}]*)\}", r"\2", t)
    t = t.replace("---", "—").replace("--", "–").replace("~", " ")
    t = re.sub(r"\\([A-Za-z]+)\s*", lambda m: GREEK.get(m.group(1), "" if m.group(1) in FORMAT else m.group(1)), t)
    t = re.sub(r"\\(.)", r"\1", t)
    t = t.replace("$", "").replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", t).strip()


FORMAT = {"mathrm", "mathbf", "mathcal", "mathbb", "mathfrak", "mathsf", "textbf", "text", "emph", "bm", "cat", "Lie",
          "operatorname", "allowbreak", "nobreak", "quad", "protect", "textit", "texttt", "left", "right", "large", "small",
          "hspace", "displaystyle", "ensuremath", "linebreak", "newline", "boldsymbol", "bar", "tilde", "hat"}


def texorpdf(t):
    while (i := t.find("\\texorpdfstring")) >= 0:
        j = t.index("{", i)
        _, j = group(t, j)
        while t[j] != "{":
            j += 1
        pdf, k = group(t, j)
        t = t[:i] + pdf + t[k:]
    return t


class Book:
    def __init__(self):
        self.parts, self.chapters = [], []
        self.on, self.back, self.app = False, False, False
        self.ch, self.thepart, self.partno = 0, None, 0
        self.cur = None

    def walk(self, rel):
        path = ROOT / (rel if rel.endswith(".tex") else rel + ".tex")
        rel = path.relative_to(ROOT).as_posix()
        text = strip(path.read_text(encoding="utf-8"))
        if self.cur and self.on:
            first = next((m for m in TOKEN.finditer(text) if m["head"] in ("chapter", "section", "part")), None)
            if text[:first.start() if first else None].strip():
                self.touch(rel)
        for m in TOKEN.finditer(text):
            line = text.count("\n", 0, m.start()) + 1
            if m["input"]:
                if m["input"] != "preamble":
                    self.walk(m["input"])
            elif m["mode"]:
                if m["mode"] == "mainmatter":
                    self.on = True
                elif m["mode"] == "appendix":
                    self.app, self.ch = True, 0
                else:
                    self.on, self.cur = False, None
            elif m["setch"]:
                self.ch = int(m["setch"])
            elif m["setpart"]:
                self.partno = int(m["setpart"])
            elif m["thepart"] is not None:
                self.thepart = None if "arabic" in m["thepart"] else m["thepart"]
            elif self.on and m["head"]:
                k = m.end()
                if text[k] == "[":
                    _, k = group(text, k, "[", "]")
                title, _ = group(text, k)
                self.head(m["head"], bool(m["star"]), plain(title), rel, line)
            elif self.on and m["env"] and self.cur:
                c = self.cur
                c["n"] += 1
                k, name = m.end(), ""
                if text[k:k + 1] == "[":
                    name, k = group(text, k, "[", "]")
                    name = " ".join(name.split())
                lab = re.match(r"\s*\\label\{([^}]+)\}", text[k:])
                c["sections"][-1]["items"].append(
                    dict(kind=KIND[m["env"]], no=f"{c['no']}.{c['n']}", name=name, file=rel, line=line,
                         label=lab.group(1) if lab else ""))

    def touch(self, rel):
        s = self.cur["sections"][-1]
        if rel not in s["files"]:
            s["files"].append(rel)

    def head(self, what, star, title, rel, line):
        if what == "part":
            if star:
                self.parts.append(dict(no="", title=title, chapters=[]))
            else:
                self.partno += 1
                self.parts.append(dict(no=f"第{self.thepart or self.partno}部", title=title, chapters=[]))
            self.cur = None
        elif what == "chapter":
            if star:
                self.cur = None
                self.parts[-1].setdefault("extra", []).append(dict(title=title, file=rel))
                return
            self.ch += 1
            no = chr(64 + self.ch) if self.app else str(self.ch)
            if self.app and self.parts[-1]["no"] != "付録":
                self.parts.append(dict(no="付録", title="", chapters=[]))
            self.cur = dict(no=no, title=title, file=rel, n=0, sec=0,
                            sections=[dict(no="", title="章のはじめ", files=[rel], line=line, items=[])])
            self.parts[-1]["chapters"].append(self.cur)
            self.chapters.append(self.cur)
        elif self.cur and what == "section":
            c = self.cur
            if not star:
                c["sec"] += 1
            c["sections"].append(dict(no="" if star else f"{c['no']}.{c['sec']}", title=title,
                                      files=[rel], line=line, items=[]))


def pages(book):
    """PDF のしおりから、章と節の始まるページを取る。"""
    try:
        import pypdf
    except ImportError:
        print("pypdf がないため、ページ番号を省きます")
        return 0
    pdf = ROOT / "physics-text.pdf"
    if not pdf.exists():
        return 0
    r = pypdf.PdfReader(str(pdf))
    labels, found = r.page_labels, {}

    def rec(items):
        for x in items:
            if isinstance(x, list):
                rec(x)
            else:
                m = re.match(r"([A-Z]|\d+)(\.\d+)?\s", x.title)
                p = r.get_destination_page_number(x)
                if m and labels[p].isdigit():
                    found.setdefault(m.group().strip(), (labels[p], p + 1))
    rec(r.outline)
    n = 0
    for c in book.chapters:
        c["page"] = found.get(c["no"])
        for s in c["sections"]:
            s["page"] = found.get(s["no"]) if s["no"] else None
            n += bool(s["page"])
    return n


e = html.escape


def name(c):
    return f"付録 {c['no']}" if c["no"].isalpha() else f"第{c['no']}章"


def fill(tpl, **kw):
    t = (HERE / tpl).read_text(encoding="utf-8")
    for k, v in kw.items():
        t = t.replace("{{" + k + "}}", v)
    left = re.findall(r"\{\{\w+\}\}", t)
    assert not left, (tpl, left)
    return t


def chapter_page(c):
    rows = []
    for s in c["sections"]:
        if s is c["sections"][0] and s["files"] == [c["file"]] and not s["items"] and len(c["sections"]) > 1:
            continue
        h = (f"§{s['no']} " if s["no"] else "") + s["title"]
        pg = f"（p. {s['page'][0]} から）" if s.get("page") else ""
        rows.append(f"<h2>{e(h)}{pg}</h2>\n<ul class=src>")
        for i, f in enumerate(s["files"]):
            at = f" の {s['line']} 行目から" if i == 0 and s["line"] > 3 else ""
            rows.append(f'<li>本文: <a href="{RAW}/{f}">{RAW}/{f}</a>{at}</li>')
        rows.append("</ul>")
        if s["items"]:
            rows.append("<ul class=items>")
            for it in s["items"]:
                nm = f"（{e(it['name'])}）" if it["name"] else ""
                lb = f" <code>{e(it['label'])}</code>" if it["label"] else ""
                rows.append(f"<li>{it['kind']} {it['no']}{nm}: {it['file']} {it['line']} 行目{lb}</li>")
            rows.append("</ul>")
    return fill("chapter.html", NAME=e(name(c)), TITLE=e(c["title"]), FILE=c["file"], SITE=SITE, REPO=REPO,
                BRANCH=BRANCH, BODY="\n".join(rows))


def row(no, title, page):
    """目次の一行。ページ番号は紙面のもの、リンク先は PDF の通し番号。"""
    href = f"physics-text.pdf#page={page[1]}" if page else "physics-text.pdf"
    return f'<a href="{href}"><b>{no}</b><span>{e(title)}</span><i></i><u>{page[0] if page else ""}</u></a>'


def home_chapter(c):
    secs = "".join(f"<li>{row(s['no'], s['title'], s.get('page'))}</li>" for s in c["sections"] if s["no"])
    return f'<li class=ch data-no="{c["no"]}">{row(c["no"], c["title"], c.get("page"))}<ul class=secs>{secs}</ul></li>'


SPECIMEN = "ch57/s05.tex"   # 表紙の横に出す紙面（この節が始まるページ）


def pictures(book):
    """PDF から表紙と紙面の画像を作る。pdftoppm がなければ、今ある画像を使う。"""
    sec = next(s for c in book.chapters for s in c["sections"] if s["no"] and s["files"][0] == SPECIMEN)
    if shutil.which("pdftoppm") and sec.get("page"):
        (OUT / "img").mkdir(exist_ok=True)
        for name, n in (("cover", 1), ("specimen", sec["page"][1])):
            subprocess.run(["pdftoppm", "-f", str(n), "-l", str(n), "-scale-to-x", "620", "-scale-to-y", "877", "-gray", "-png",
                            "-singlefile", str(ROOT / "physics-text.pdf"), str(OUT / "img" / name)], check=True)
    return sec


def recent():
    """最近直した誤りと、イシューの件数。GitHub から取れなければ、前回の recent.json を使う。"""
    f = HERE / "recent.json"
    try:
        def get(path):
            r = urllib.request.Request("https://api.github.com/" + path, headers={"Accept": "application/vnd.github+json"})
            if os.environ.get("GH_TOKEN"):
                r.add_header("Authorization", "Bearer " + os.environ["GH_TOKEN"])
            return json.load(urllib.request.urlopen(r, timeout=20))
        q = "search/issues?per_page=1&q=repo:ruca-maths/physics-text+is:issue+is:"
        done = [i for i in get("repos/ruca-maths/physics-text/issues?state=closed&sort=updated&direction=desc&per_page=100")
                if "pull_request" not in i and i["state_reason"] == "completed"]
        pick = [i for i in done if re.match(r"\[誤り\] 第\d+章", i["title"]) and len(i["title"]) < 75]
        if pick:
            data = dict(at=datetime.datetime.now(datetime.timezone.utc).isoformat(), open=get(q + "open")["total_count"], closed=get(q + "closed")["total_count"],
                        fixes=[dict(n=i["number"], t=i["title"], at=i["closed_at"]) for i in sorted(pick, key=lambda i: i["closed_at"], reverse=True)[:5]])
            f.write_text(json.dumps(data, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    except Exception as x:
        print("GitHub から取れなかったので、前回の一覧を使います:", type(x).__name__)
    return json.loads(f.read_text(encoding="utf-8"))


def tidy(t):
    """イシューの題名から、先頭の [誤り] を外す。"""
    return re.sub(r"\s+:\s+", "：", re.sub(r"^\[誤り\]\s*", "", t))


def day(iso, year=False):
    t = datetime.datetime.fromisoformat(iso.replace("Z", "+00:00")).astimezone(datetime.timezone(datetime.timedelta(hours=9)))
    return (f"{t.year}年" if year else "") + f"{t.month}月{t.day}日"


def macros():
    """preamble.tex の数式マクロを、送信ページの数式表示（KaTeX）用に写す。"""
    t = strip((ROOT / "preamble.tex").read_text(encoding="utf-8"))
    out = {}
    for m in re.finditer(r"\\(?:re)?newcommand\{(\\(?:[A-Za-z]+|\d))\}(?:\[\d\])?(?=\{)", t):
        body, _ = group(t, m.end())
        if not re.search(r"\\(ref|cite|section|text(bf|sf)|RLabel|LHeur|bfseries|arabic|makeatletter|relax|hskip)|@|第|部|証明|目次|\\ignorespaces", body):
            out[m[1]] = body
    for m in re.finditer(r"\\DeclareMathOperator(\*?)\{(\\[A-Za-z]+)\}(?=\{)", t):
        body, _ = group(t, m.end())
        out[m[2]] = f"\\operatorname{m[1]}{{{body}}}"
    for m in re.finditer(r"\\DeclarePairedDelimiterX?\{(\\[A-Za-z]+)\}(?:\[\d\])?(?=\{)", t):
        left, i = group(t, m.end())
        right, i = group(t, i)
        inner = group(t, i)[0] if "DelimiterX" in m[0] else "#1"
        out[m[1]] = f"{left} {inner} {right}".replace("\\delimsize", "")
    return "window.BOOK_MACROS = " + json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True) + ";\n"


def main():
    b = Book()
    b.walk("main")
    np = pages(b)
    ai, home, jump = [], [], []
    for p in b.parts:
        t = " ".join(x for x in (p["no"], p["title"]) if x)
        ai.append(f"<h3>{e(t)}</h3>\n<ul>")
        pid = "p" + (re.sub(r"[第部]", "", p["no"]) if p["no"].startswith("第") else "end" if not p["no"] else "app")
        jump.append(f'<a href="#{pid}">{e(p["no"] or p["title"])}</a>')
        home.append(f'<section id="{pid}"><h3>{e(t).replace(" ", "　", 1)}</h3><ol>')
        for c in p["chapters"]:
            pg = f"（p. {c['page'][0]} から）" if c.get("page") else ""
            u = f"{SITE}/ai/ch/{c['no']}.html"
            ai.append(f'<li>{e(name(c))} {e(c["title"])}{pg}: <a href="ch/{c["no"]}.html">{u}</a></li>')
            home.append(home_chapter(c))
        for x in p.get("extra", []):
            ai.append(f'<li>{e(x["title"])}: <a href="{RAW}/{x["file"]}">{RAW}/{x["file"]}</a></li>')
        ai.append("</ul>")
        home.append("</ol></section>")
    size = (ROOT / "physics-text.pdf").stat().st_size / 1e6
    nums = [c["no"] for c in b.chapters if c["no"].isdigit()]
    common = dict(SITE=SITE, REPO=REPO, BRANCH=BRANCH, RAW=RAW)
    # 全部できてから書き込む（途中で失敗したとき、前のサイトを壊さない）
    out = {f"ai/ch/{c['no']}.html": chapter_page(c) for c in b.chapters}
    out["ai/index.html"] = fill("ai.html", CHAPTERS="\n".join(ai), LAST=nums[-1], **common)
    sec, news = pictures(b), recent()
    import pypdf
    pdf = pypdf.PdfReader(str(ROOT / "physics-text.pdf"))
    made = pdf.metadata.creation_date.isoformat()
    front = re.search(r"(\d{4}年\d+月)\\par", (ROOT / "main.tex").read_text(encoding="utf-8"))
    fixes = "\n".join(
        f"<li><time>{day(i['at'])}</time>{e(tidy(i['t']))}（<a href=\"{REPO}/issues/{i['n']}\">#{i['n']}</a>）</li>" for i in news["fixes"])
    out["index.html"] = fill(
        "home.html", CHAPTERS="\n".join(home), JUMP=" ".join(jump), BOOKDATE=front[1] if front else "", PAGES=f"{len(pdf.pages):,}", SIZE=f"{size:.0f}",
        PDFDATE=day(made, True), OFFSET=str(sec["page"][1] - int(sec["page"][0])), SPECPDF=str(sec["page"][1]), SPECPAGE=sec["page"][0], SPECSEC=sec["no"],
        RECENT=fixes, CLOSED=f"{news['closed']:,}", OPEN=str(news["open"]), RECENTDATE=day(news["at"], True), **common)
    out["send/macros.js"] = macros()
    out["send/index.html"] = fill("send.html", **common)
    (OUT / "ai/ch").mkdir(parents=True, exist_ok=True)
    (OUT / "send").mkdir(exist_ok=True)
    for old in (OUT / "ai/ch").glob("*.html"):
        old.unlink()
    for rel, text in out.items():
        (OUT / rel).write_text(text, encoding="utf-8")
    shutil.copy(HERE / "site.css", OUT / "site.css")
    shutil.copy(HERE / "send.js", OUT / "send/send.js")
    shutil.copy(HERE / "home.js", OUT / "home.js")
    ns = sum(len(c["sections"]) for c in b.chapters)
    ni = sum(len(s["items"]) for c in b.chapters for s in c["sections"])
    print(f"章 {len(b.chapters)}・節 {ns}・定理など {ni}・ページのわかった節 {np}")
    return b


if __name__ == "__main__":
    main()
