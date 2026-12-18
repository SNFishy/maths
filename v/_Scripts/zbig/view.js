// Big gradient-tile cards (Practise page top row).  await dv.view("_Scripts/zbig", {items: [[page, icon, title, desc], ...]})
if (typeof dv !== "undefined") {
  const esc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const G = ["g1", "g3", "g4", "g5", "g2", "g6"];
  const root = dv.container.createDiv({ cls: "zb" });
  root.innerHTML = ((input && input.items) || []).map(([p, ic, t, d], i) => `<a class="zb-c" data-l="${esc(p)}"><span class="zb-i" style="background:var(--${G[i % G.length]})">${window.ZI ? window.ZI(ic, 24) : ""}</span><b>${esc(t)}</b><span>${esc(d)}</span></a>`).join("");
  root.querySelectorAll("[data-l]").forEach(a => a.onclick = e => { e.preventDefault(); app.workspace.openLinkText(a.dataset.l, "", false); });
}
