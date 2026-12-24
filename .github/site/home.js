"use strict";
{
const $ = i => document.getElementById(i), base = $("prompt").textContent;
const store = { get: k => { try { return localStorage.getItem(k); } catch { return null; } }, set: (k, v) => { try { v == null ? localStorage.removeItem(k) : localStorage.setItem(k, v); } catch {} } };

// 押した瞬間にコピーする（iPhone は、別の画面を開いたあとではコピーできない）
const copyNow = t => {
  const wrote = navigator.clipboard?.writeText(t).then(() => true, () => false) ?? Promise.resolve(false);
  const a = document.createElement("textarea");
  a.value = t; a.readOnly = true; a.style.cssText = "position:fixed;top:0;left:0;opacity:0;font-size:16px";
  document.body.append(a); a.select(); a.setSelectionRange(0, t.length);
  let ok = false; try { ok = document.execCommand("copy"); } catch {}
  a.remove();
  return wrote.then(w => w || ok);
};

const text = () => { const w = $("where").value.trim(); return w ? base + "\n気になっているところ：" + w : base; };
const sync = () => {
  $("prompt").textContent = text();
  for (const a of $("apps").children) if (a.dataset.q) a.href = a.dataset.q + encodeURIComponent(text());
};
$("where").value = store.get("pt-where") || "";
$("where").addEventListener("input", () => { store.set("pt-where", $("where").value || null); sync(); });
$("where").addEventListener("keydown", e => { if (e.key === "Enter" && !e.isComposing) $("copy").click(); });
sync();

const copied = async app => {
  const ok = await copyNow(text());
  $("said").textContent = !ok ? "コピーできませんでした。上の文を選んでコピーしてください。" : app ? "コピーしました。文が入っていなければ貼り付けてください。" : "コピーしました。";
  if (ok) store.set("pt-asked", Date.now());
};
$("copy").addEventListener("click", () => copied());
for (const a of $("apps").children) a.addEventListener("click", () => { copied(a.textContent); });

// AI の画面から戻ってきたら、次に開くページを知らせる
const welcome = () => {
  const t = +store.get("pt-asked");
  if (document.visibilityState === "visible" && t && Date.now() - t > 4000 && Date.now() - t < 864e5) $("back").hidden = false;
};
document.addEventListener("visibilitychange", welcome);
welcome();
$("nope").addEventListener("click", () => { $("back").hidden = true; store.set("pt-asked", null); });

// 目次を絞り込む
const norm = s => s.normalize("NFKD").replace(/[\u0300-\u036f]/g, "").toLowerCase().replace(/[\s・–—-]/g, "");
const parts = [...$("list").children].map(el => ({ el, chs: [...el.querySelectorAll(".ch")].map(c => ({
  el: c, no: c.dataset.no.toLowerCase(), head: norm(c.querySelector("a span").textContent),
  secs: [...c.querySelectorAll(".secs li")].map(l => [l, l.querySelector("b").textContent.toLowerCase(), norm(l.querySelector("span").textContent)]) })) }));
$("all").addEventListener("change", () => $("toc").classList.toggle("all", $("all").checked));
$("q").addEventListener("input", () => {
  const n = norm($("q").value.replace(/^\s*第|章\s*$|^\s*§/g, "").replace(/^\s*付録/, "")), num = /^(\d+|a)$/.test(n), sec = /^(\d+|a)\.\d+$/.test(n);
  let ch = 0, se = 0;
  for (const p of parts) {
    let any = false;
    for (const c of p.chs) {
      let hits = 0;
      for (const [l, no, t] of c.secs) { const h = !!n && !num && (sec ? no === n : t.includes(n)); l.classList.toggle("hit", h); hits += h; }
      const own = !!n && !sec && (num ? c.no === n : c.head.includes(n));
      c.el.hidden = !!n && !hits && !own;
      c.el.classList.toggle("open", hits > 0 || (num && own)); c.el.classList.toggle("whole", num && own);
      any ||= !c.el.hidden; ch += own; se += hits;
    }
    p.el.hidden = !any;
  }
  $("hits").hidden = !n;
  $("hits").textContent = ch || se ? [ch && ch + " 章", se && se + " 節"].filter(Boolean).join("と ") + "が見つかりました。" : "見つかりませんでした。";
});
}
