"use strict";
{
const NEW = "https://github.com/ruca-maths/physics-text/issues/new?template=ai_proposal.yml";
const MAX_URL = 7500;     // GitHub は 8,190 字くらいを超える URL を受け付けない
const MAX_BODY = 60000;   // イシューの本文は 65,536 字まで
const KEYS = { title: ["題名", "タイトル", "title"], location: ["章・節", "章節", "場所", "location"], kind: ["種類", "kind"] };

/** AI の答えから、題名・章・節・種類・本文を取り出す。前置きや囲みがあっても読めるようにする。 */
const parse = raw => {
  const out = { title: "", location: "", kind: "", report: "" };
  let lines = raw.replace(/\r\n?/g, "\n").replace(/[\u200b\ufeff]/g, "").split("\n");
  const head = l => {
    const m = l.match(/^[\s>*_#-]*([^\s:：*_]+?)[*_]*\s*[:：]\s*[*_]*\s*(.*?)\s*$/);
    if (!m) return null;
    const k = Object.keys(KEYS).find(k => KEYS[k].includes(m[1].toLowerCase()));
    return k ? [k, m[2].replace(/^\*+|\*+$/g, "")] : null;
  };
  const first = lines.findIndex(l => head(l)?.[0] === "title");
  if (first < 0) { out.report = raw.trim(); return out; }
  // 題名より前にある囲み（~~~~ や ```）と同じ印の行で、修正案が終わる
  const fence = lines.slice(0, first).reverse().map(l => l.match(/^\s*(~{3,}|`{3,})/)).find(Boolean)?.[1];
  lines = lines.slice(first);
  if (fence) {
    const close = l => { const t = l.trim(); return t[0] === fence[0] && t.length >= fence.length && !t.replaceAll(fence[0], ""); };
    let inner = false, end = -1;
    for (let i = 0; i < lines.length; i++) {
      const t = lines[i].trim(), m = t.match(/^(~{3,}|`{3,})(.*)$/);
      if (!m) continue;
      if (inner) { if (!m[2]) inner = false; }
      else if (m[2]) inner = true;
      else if (close(t)) { end = i; break; }
      else inner = true;
    }
    if (end >= 0) lines = lines.slice(0, end);
  }
  let i = 0;
  for (; i < lines.length; i++) {
    const h = head(lines[i]);
    if (h) { out[h[0]] = h[1]; continue; }
    if (/^\s*-{3,}\s*$/.test(lines[i])) { i++; break; }
    if (lines[i].trim()) break;
  }
  out.report = lines.slice(i).join("\n").trim();
  return out;
};
const link = f => NEW + Object.entries(f).filter(([, v]) => v).map(([k, v]) => "&" + k + "=" + encodeURIComponent(v)).join("");

/** 送り方を決める。URL に収まれば全部、収まらなければ本文だけ別に貼ってもらう。 */
const plan = f => {
  const g = { title: f.title.trim(), location: f.location.trim(), kind: f.kind.trim(), report: f.report.trim() };
  const missing = [["title", "題名"], ["location", "章・節"], ["kind", "種類"], ["report", "修正案"]].filter(([k]) => !g[k]).map(x => x[1]);
  const all = link(g), short = all.length <= MAX_URL;
  let rest = link({ title: g.title, location: g.location, kind: g.kind });
  if (rest.length > MAX_URL) rest = NEW;
  return { missing, long: !short, url: short ? all : rest, tooBig: g.report.length > MAX_BODY };
};

if (typeof document === "undefined") module.exports = { parse, plan, MAX_URL };
else {
const $ = i => document.getElementById(i), F = ["title", "location", "kind", "report"];
const LABEL = { title: "題名", location: "章・節", kind: "種類" };
const KINDS = ["誤植・表記", "数学的な誤り", "証明の不備・飛躍", "物理的な解釈の誤り", "参照・文献の誤り", "説明がわかりにくい", "その他"];
const REDO = "修正案を、案内のページの書式どおりに出し直してください。「題名:」「章・節:」「種類:」の三行、区切りの ---、本文の順に、全体を一つのコードブロックに入れてください。";
const store = { get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} } };
const el = (tag, props = {}, ...kids) => { const e = Object.assign(document.createElement(tag), props); e.append(...kids); return e; };
const copyNow = t => {   // 押した瞬間にコピーする（別の画面を開いたあとではコピーできない）
  const wrote = navigator.clipboard?.writeText(t).then(() => true, () => false) ?? Promise.resolve(false);
  const a = el("textarea", { value: t, readOnly: true });
  a.style.cssText = "position:fixed;top:0;left:0;opacity:0;font-size:16px";
  document.body.append(a); a.select(); a.setSelectionRange(0, t.length);
  let ok = false; try { ok = document.execCommand("copy"); } catch {}
  a.remove();
  return wrote.then(w => w || ok);
};

/** 修正案を読みやすく表示する。文字はすべて textContent で入れる。 */
const render = md => {
  const box = $("body"); box.replaceChildren();
  let para = [], list = null, code = null, mark = "";
  const flush = () => { if (para.length) box.append(el("p", { textContent: para.join("\n") })); para = []; list = null; };
  for (const l of md.split("\n")) {
    const m = l.match(/^\s*(`{3,}|~{3,})/);
    if (code) { if (m && l.trim() === mark) { box.append(el("pre", { textContent: code.join("\n") })); code = null; } else code.push(l); continue; }
    if (m) { flush(); code = []; mark = m[1]; continue; }
    const h = l.match(/^#{1,6}\s+(.*)/), b = l.match(/^\s*[-*]\s+(.*)/);
    if (h) { flush(); box.append(el("h3", { textContent: h[1] })); }
    else if (b) { if (!list) { flush(); list = el("ul"); box.append(list); } list.append(el("li", { textContent: b[1] })); }
    else if (!l.trim()) flush();
    else { if (list) { flush(); } para.push(l); }
  }
  if (code) box.append(el("pre", { textContent: code.join("\n") }));
  flush();
  math(box);
};
/** $…$ を数式にする。読み込めなければ TeX のまま見せる。 */
let katexReady;
const math = box => {
  const T = /\$\$([\s\S]+?)\$\$|\\\[([\s\S]+?)\\\]|\$((?:\\.|[^$\\\n])+?)\$|\\\((.+?)\\\)/g;
  if (!/\$|\\\(|\\\[/.test(box.textContent)) return;
  katexReady ??= new Promise((ok, ng) => {
    const u = "https://cdn.jsdelivr.net/npm/katex@0.16.22/dist/katex.min.";
    document.head.append(el("link", { rel: "stylesheet", href: u + "css", integrity: "sha384-5TcZemv2l/9On385z///+d7MSYlvIEw9FuZTIdZ14vJLqWphw7e7ZPuOiCHJcFCP", crossOrigin: "anonymous" }),
      el("script", { src: u + "js", integrity: "sha384-cMkvdD8LoxVzGF/RPUKAcvmm49FQ0oxwDF3BGKtDXcEc+T1b2N+teh/OJfpU0jr6", crossOrigin: "anonymous", onload: ok, onerror: ng }));
  });
  katexReady.then(() => {
    for (const e of box.querySelectorAll("p,li,h3")) {
      const t = e.textContent; let at = 0; const out = [];
      for (const m of t.matchAll(T)) {
        out.push(t.slice(at, m.index)); at = m.index + m[0].length;
        const s = el("span"), tex = (m[1] ?? m[2] ?? m[3] ?? m[4]).replace(/\\(abs|norm|paren|ip|pair|set|comm)(\*|\[[^\]]*\])/g, "\\$1");
        try { katex.render(tex, s, { displayMode: !!(m[1] ?? m[2]), throwOnError: true, trust: false, strict: "ignore", macros: { ...(window.BOOK_MACROS || {}) } }); out.push(s); }
        catch { out.push(m[0]); }
      }
      if (at) e.replaceChildren(...out, t.slice(at));
    }
  }, () => { katexReady = null; });
};

const now = () => Object.fromEntries(F.map(k => [k, $(k).value]));
let redo = false;
const update = () => {
  const f = now(), p = plan(f);
  $("vt").textContent = f.title || "（題名なし）"; $("vl").textContent = f.location || "（章・節なし）"; $("vk").textContent = f.kind || "（種類なし）";
  const stop = p.missing.length > 0 || p.tooBig;
  $("miss").textContent = p.tooBig ? "長すぎて一つのイシューに入りません。AI に、問題ごとに分けてもらってください。" : p.missing.length ? p.missing.join("、") + "が空です。" : "";
  if (stop) $("open").removeAttribute("href"); else $("open").href = p.url;
  $("open").setAttribute("aria-disabled", stop);
  $("open").textContent = p.long ? "修正案をコピーして、投稿画面を開く" : "投稿画面を開く";
  $("how").textContent = p.long ? "この修正案は長いので、本文だけは手で貼ってもらう必要があります。下のボタンで本文がコピーされるので、開いた画面の「修正案」の欄に貼り付けてください。題名、章・節、種類は記入されています。"
    : "題名から本文まで記入された状態で開きます。「確認」にチェックを入れて「Create」を押すと送られます。";
  store.set("pt-draft", JSON.stringify(f));
};
const note = () => {
  const pb = $("problem"); pb.hidden = !redo; if (!redo) return;
  const b = el("button", { type: "button", textContent: "書き直しを頼む文をコピー" }), m = el("span", { className: "said" });
  b.addEventListener("click", async () => { m.textContent = await copyNow(REDO) ? " コピーしました。" : " " + REDO; });
  pb.replaceChildren(el("p", { textContent: "決まった書式になっていないところがありました。最初から最後までコピーできているか確かめて、空いているところは書き足してください。AI に書き直してもらうこともできます。" }), el("p", {}, b, m));
};
/** 足りない欄だけを、その場で書けるように並べる（スマートフォン） */
const ask = () => {
  const box = $("need"), f = now(); box.replaceChildren();
  for (const k of ["title", "location", "kind"]) if (!f[k].trim()) {
    const id = "need-" + k, i = k === "kind" ? el("select", { id }, el("option", { value: "", textContent: "選んでください" }), ...KINDS.map(n => el("option", { value: n, textContent: n })))
      : el("input", { id, type: "text", autocomplete: "off", placeholder: k === "title" ? "[誤り] 第12章 §12.3: 符号が逆" : "第12章 §12.3、定理 12.9" });
    i.addEventListener("input", () => { $(k).value = i.value; update(); });
    box.append(el("div", { className: "f" }, el("label", { htmlFor: id, textContent: LABEL[k] }), i));
  }
};
const show = on => { $("s1").hidden = on; $("s2").hidden = !on; };
const load = f => { F.forEach(k => { $(k).value = f[k] || ""; }); $("after").hidden = true; note(); ask(); render($("report").value); update(); show(true); };
const say = t => { $("pastemsg").textContent = t; };
const read = raw => {
  if (!raw.trim()) return say("コピーされた文がありません。");
  if (/physics-text\/ai\/ を読んで/.test(raw) && !/題名/.test(raw)) return say("これは AI に渡す文のほうです。AI の答えをコピーしてきてください。");
  const f = parse(raw);
  redo = !f.title || !f.location || !f.kind || !f.report || !/^#{1,6}\s/m.test(f.report);
  say(""); load(f); scrollTo(0, 0); $("s2h").focus({ preventScroll: true });
};
$("pastebtn").addEventListener("click", async () => {
  let t;
  try { t = await navigator.clipboard.readText(); }
  catch { $("paste").focus(); return say("ボタンでは貼り付けられませんでした。上の欄に直接貼り付けてください。"); }
  read(t);
});
$("paste").addEventListener("input", () => { if ($("paste").value.trim().length > 30) read($("paste").value); });
let soon;
F.forEach(k => $(k).addEventListener("input", () => { update(); if (k === "report" && !$("view").hidden) { clearTimeout(soon); soon = setTimeout(() => render($("report").value), 250); } }));
for (const n of KINDS) $("kinds").append(el("option", { value: n }));
// ページのどこでも Ctrl+V で貼り付けられるようにする（入力欄の中では、ふつうの貼り付けのまま）
document.addEventListener("paste", e => {
  if (/INPUT|TEXTAREA/.test(e.target.tagName) || $("s1").offsetParent === null) return;
  e.preventDefault(); read(e.clipboardData.getData("text/plain"));
});
const editing = on => {
  $("edit").hidden = !on; $("view").hidden = $("need").hidden = on; $("toggle").textContent = on ? "読み返す" : "文を直す";
  if (!on) { ask(); render($("report").value); update(); }
};
$("toggle").addEventListener("click", () => editing($("edit").hidden));
$("again").addEventListener("click", () => { $("paste").value = ""; store.set("pt-draft", null); editing(false); store.set("pt-draft", null); show(false); say(""); scrollTo(0, 0); });
$("open").addEventListener("click", e => {
  const p = plan(now());
  if (p.missing.length || p.tooBig) { e.preventDefault(); const i = $("need").querySelector("input,select"); if (i?.offsetParent) i.focus(); return; }
  if (p.long) copyNow($("report").value.trim());
  $("after").hidden = false;
});
$("sent").addEventListener("click", () => { for (const k of ["pt-asked", "pt-where"]) store.set(k, null); $("again").click(); });
store.set("pt-asked", null);
try { const d = JSON.parse(store.get("pt-draft")); if (d && d.report) load(d); } catch {}
}
}
