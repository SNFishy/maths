// Photos of your handwritten working, kept on this device and shown beside the mark scheme so you can mark yourself.
//   await dv.view("_Scripts/photo", {code, where: "paper" | "ms", marks})
// Photos are stored in this browser's IndexedDB (database "oc-photos"), keyed by paper code. They are not read automatically:
// you compare your working with the mark scheme and give yourself the marks. A self-mark is saved to _Data/paper-results.json.
const PH_DB = "oc-photos";
const phEsc = s => String(s == null ? "" : s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const phOpen = () => new Promise((res, rej) => { const r = indexedDB.open(PH_DB, 1); r.onupgradeneeded = () => r.result.createObjectStore("p", { keyPath: "id" }); r.onsuccess = () => res(r.result); r.onerror = () => rej(r.error); });
const phTx = async (mode, f) => { const db = await phOpen(); return new Promise((res, rej) => { const t = db.transaction("p", mode), s = t.objectStore("p"); const out = f(s); t.oncomplete = () => res(out && out.result !== undefined ? out.result : out); t.onerror = () => rej(t.error); }); };
const phAll = async code => { const all = await phTx("readonly", s => s.getAll()); return (all || []).filter(x => x.code === code).sort((a, b) => a.t - b.t); };
// shrink big camera photos so storage stays small (longest side 1800 px, JPEG)
const phShrink = file => new Promise(res => { const img = new Image(), u = URL.createObjectURL(file); img.onload = () => { const k = Math.min(1, 1800 / Math.max(img.width, img.height)), c = document.createElement("canvas"); c.width = Math.round(img.width * k); c.height = Math.round(img.height * k); c.getContext("2d").drawImage(img, 0, 0, c.width, c.height); URL.revokeObjectURL(u); c.toBlob(b => res(b || file), "image/jpeg", 0.85); }; img.onerror = () => { URL.revokeObjectURL(u); res(file); }; img.src = u; });
if (typeof dv !== "undefined") {
  const o = input || {}, code = o.code, ad = app.vault.adapter;
  const rj = async (p, d) => { try { if (await ad.exists(p)) return JSON.parse(await ad.read(p)); } catch (e) {} return d; };
  const wj = async (p, v) => { if (!(await ad.exists("_Data"))) await ad.mkdir("_Data"); await ad.write(p, JSON.stringify(v)); };
  const root = dv.container.createDiv({ cls: "ot ph ph-" + (o.where || "paper") });
  const urls = []; const free = () => { while (urls.length) URL.revokeObjectURL(urls.pop()); };
  let side = o.where === "ms" && localStorage.getItem("oc-ph-side") !== "0", zoom = null;
  const add = async files => { for (const f of files) { if (!/^image\//.test(f.type)) continue; const b = await phShrink(f); await phTx("readwrite", s => s.put({ id: `${code}-${Date.now()}-${Math.random().toString(36).slice(2, 7)}`, code, t: Date.now(), blob: b })); } draw(); };
  const draw = async () => {
    free(); let L = []; try { L = await phAll(code); } catch (e) { root.innerHTML = `<div class="ot-muted">Photos need browser storage (IndexedDB), which is turned off here.</div>`; return; }
    const pics = L.map(x => { const u = URL.createObjectURL(x.blob); urls.push(u); return Object.assign({ u }, x); });
    const input = `<label class="ot-btn ph-add">📷 ${L.length ? "Add another photo" : "Add a photo of your working"}<input type="file" accept="image/*" capture="environment" multiple hidden></label>`;
    if (o.where !== "ms") {
      root.innerHTML = `<div class="ph-bar"><div><b>Working on paper?</b><span class="ot-muted">Take a photo of each page when you finish. It opens beside the mark scheme so you can mark yourself. Photos stay on this device.</span></div>${input}</div>
        ${pics.length ? `<div class="ph-th">${pics.map(p => `<span class="ph-tw"><img src="${p.u}" data-id="${p.id}"><button class="ph-x" data-id="${p.id}" title="Delete">✕</button></span>`).join("")}<a class="ot-btn is-main ph-ms">Open the mark scheme beside my photos ▶</a></div>` : ""}`;
    } else {
      document.body.classList.toggle("oc-ph-side", side && pics.length > 0);
      root.innerHTML = `<div class="ph-bar"><div><b>Your handwritten working</b><span class="ot-muted">Photos are not read automatically: go down the mark scheme, compare each line with your working and give yourself the marks.</span></div>${input}${pics.length ? `<button class="ot-btn ph-side">${side ? "Show photos inline" : "Show photos beside the mark scheme"}</button>` : ""}</div>
        ${pics.length ? `<div class="ph-panel ${side ? "is-side" : ""}"><div class="ph-ph">${pics.map((p, i) => `<figure><img src="${p.u}" data-id="${p.id}"><figcaption>Page ${i + 1} <button class="ph-x" data-id="${p.id}" title="Delete">✕</button></figcaption></figure>`).join("")}</div>
          <div class="ph-self"><span class="ot-k">Self-mark</span><input class="ph-sc" type="number" min="0" max="${o.marks || 100}" placeholder="0"><span>/ ${o.marks || "?"}</span><button class="ot-btn is-good ph-save">Save score</button><span class="ph-msg ot-muted"></span></div></div>` : `<div class="ot-muted">No photos for ${phEsc(code)} yet. Add them here, or from the paper page while you work.</div>`}`;
    }
    const fi = root.querySelector("input[type=file]"); fi.onchange = () => add([...fi.files]);
    root.querySelectorAll(".ph-x").forEach(b => b.onclick = async e => { e.stopPropagation(); if (!b.dataset.armed) { b.dataset.armed = 1; b.textContent = "Delete?"; return; } await phTx("readwrite", s => s.delete(b.dataset.id)); draw(); });
    root.querySelectorAll("img").forEach(im => im.onclick = () => { const z = document.createElement("div"); z.className = "ph-zoom"; z.innerHTML = `<img src="${im.src}"><span>Tap to close · scroll or pinch to zoom</span>`; z.onclick = () => z.remove(); document.body.appendChild(z); });
    const ms = root.querySelector(".ph-ms"); if (ms) ms.onclick = e => { e.preventDefault(); localStorage.setItem("oc-ph-side", "1"); app.workspace.openLinkText(o.ms || `${code} Mark Scheme`, "", false); };
    const sd = root.querySelector(".ph-side"); if (sd) sd.onclick = () => { side = !side; localStorage.setItem("oc-ph-side", side ? "1" : "0"); draw(); };
    const sv = root.querySelector(".ph-save"); if (sv) sv.onclick = async () => {
      const v = Number(root.querySelector(".ph-sc").value), of = o.marks || 0, m = root.querySelector(".ph-msg");
      if (!(v >= 0) || (of && v > of) || root.querySelector(".ph-sc").value === "") { m.textContent = `Enter a mark from 0 to ${of}.`; return; }
      const P = await rj("_Data/papers.json", []), p = P.find(x => x.code === code) || {};
      const R = await rj("_Data/paper-results.json", []); R.push({ code, paper: p.paper, t: Date.now(), got: v, of, self: 1, photo: 1 }); await wj("_Data/paper-results.json", R);
      const A = await rj("_Data/activity.json", []); A.push({ t: Date.now(), k: "paper", s: of ? v / of : 0, c: null, p: code }); await ad.write("_Data/activity.json", JSON.stringify(A.slice(-20000)));
      window.dispatchEvent(new CustomEvent("xr-change", { detail: code }));
      m.textContent = `Saved ${v}/${of}. It shows in your score history on the paper and on Practice Papers.`;
    };
  };
  await draw();
  const mo = new MutationObserver(() => { if (!root.isConnected) { document.body.classList.remove("oc-ph-side"); free(); mo.disconnect(); } }); mo.observe(document.body, { childList: true, subtree: true });
}
