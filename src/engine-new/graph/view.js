// Graph Lab: interactive graphs.  await dv.view("_Scripts/graph", {mode: "transform" | "polar" | "phase" | "dist"})  (no mode = all four as tabs)
// Uses window.ocMath (mathcheck) to read typed functions, so anything you can type as an answer you can plot.
const GL_K = s => { try { return window.katex ? katex.renderToString(s, { throwOnError: false }) : s; } catch (e) { return s; } };
const GL_F = { "x^2": "x^2", "x^3": "x^3", "sin x": "sin(x)", "cos x": "cos(x)", "tan x": "tan(x)", "e^x": "e^x", "ln x": "ln(x)", "|x|": "abs(x)", "1/x": "1/x", "√x": "sqrt(x)", "1/x^2": "1/x^2" };
const GL_POLAR = [["Cardioid", "a(1 + cos θ)"], ["Rose", "a sin(bθ)"], ["Limaçon", "1 + a cos θ"], ["Spiral", "aθ"], ["Lemniscate", "a sqrt(abs(cos 2θ))"], ["Circle", "2a cos θ"], ["Butterfly", "e^(sin θ) - a cos(4θ)"]];
const GL_PHASE = [["Linear system (use the sliders)", null, null], ["Pendulum", "y", "-sin(x)"], ["Damped pendulum", "y", "-sin(x) - 0.3y"], ["Predator–prey (Lotka–Volterra)", "x(1 - y)", "y(x - 1)"], ["Van der Pol", "y", "(1 - x^2)y - x"], ["Competing species", "x(3 - x - 2y)", "y(2 - x - y)"]];
const glLgam = z => { const g = 7, c = [0.99999999999980993, 676.5203681218851, -1259.1392167224028, 771.32342877765313, -176.61502916214059, 12.507343278686905, -0.13857109526572012, 9.9843695780195716e-6, 1.5056327351493116e-7];
  if (z < 0.5) return Math.log(Math.PI / Math.sin(Math.PI * z)) - glLgam(1 - z); z -= 1; let x = c[0]; for (let i = 1; i < g + 2; i++) x += c[i] / (z + i); const t = z + g + 0.5; return 0.5 * Math.log(2 * Math.PI) + (z + 0.5) * Math.log(t) - t + Math.log(x); };
const glErf = x => { const s = Math.sign(x); x = Math.abs(x); const t = 1 / (1 + 0.3275911 * x); const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return s * y; };
const glPhi = z => 0.5 * (1 + glErf(z / Math.SQRT2));
if (typeof dv !== "undefined") {
  if (!window.ocMath) { try { await dv.view("_Scripts/mathcheck"); } catch (e) {} }
  const M = window.ocMath, o = input || {};
  const root = dv.container.createDiv({ cls: "ot gl" });
  const css = n => getComputedStyle(document.body).getPropertyValue(n).trim();
  const fn = (txt, vars) => { try { const e = M.parse(String(txt).replace(/θ/g, "theta")); return V => M.evalAt(e, V); } catch (err) { return null; } };
  const MODES = [["transform", "Transformations"], ["polar", "Polar curves"], ["phase", "Phase portraits"], ["dist", "Distributions"]];
  let mode = o.mode || localStorage.getItem("oc-gl-mode") || "transform";
  // ---------------------------------------------------------------- a pannable, zoomable canvas with axes
  const plot = (host, opts) => {
    const cv = document.createElement("canvas"); cv.className = "gl-cv"; host.appendChild(cv);
    const V = Object.assign({ cx: 0, cy: 0, sx: 10 }, opts.view || {});   // sx = half-width in units
    let W = 0, H = 0, dpr = 1;
    const X = x => W / 2 + (x - V.cx) * W / (2 * V.sx), Y = y => H / 2 - (y - V.cy) * W / (2 * V.sx);
    const ix = px => V.cx + (px - W / 2) * 2 * V.sx / W, iy = py => V.cy - (py - H / 2) * 2 * V.sx / W;
    const draw = () => {
      const r = cv.getBoundingClientRect(); dpr = window.devicePixelRatio || 1; W = r.width; H = r.height; cv.width = W * dpr; cv.height = H * dpr;
      const g = cv.getContext("2d"); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
      const step = (() => { const raw = V.sx / 5, p = Math.pow(10, Math.floor(Math.log10(raw))); return [1, 2, 5, 10].map(k => k * p).find(s => s >= raw); })();
      g.lineWidth = 1; g.font = "11px sans-serif"; g.fillStyle = css("--text-faint") || "#888";
      for (let x = Math.ceil(ix(0) / step) * step; x <= ix(W); x += step) { g.strokeStyle = "rgba(128,128,128,.13)"; g.beginPath(); g.moveTo(X(x), 0); g.lineTo(X(x), H); g.stroke(); if (Math.abs(x) > 1e-9) g.fillText(+x.toFixed(6), X(x) + 2, Math.min(H - 4, Math.max(12, Y(0) + 12))); }
      for (let y = Math.ceil(iy(H) / step) * step; y <= iy(0); y += step) { g.strokeStyle = "rgba(128,128,128,.13)"; g.beginPath(); g.moveTo(0, Y(y)); g.lineTo(W, Y(y)); g.stroke(); if (Math.abs(y) > 1e-9) g.fillText(+y.toFixed(6), Math.min(W - 30, Math.max(2, X(0) + 4)), Y(y) - 2); }
      g.strokeStyle = "rgba(160,160,160,.6)"; g.lineWidth = 1.2; g.beginPath(); g.moveTo(0, Y(0)); g.lineTo(W, Y(0)); g.moveTo(X(0), 0); g.lineTo(X(0), H); g.stroke();
      opts.draw(g, { X, Y, ix, iy, W, H, V });
    };
    const curve = (g, T, f, col, w, dash) => {      // y = f(x), breaking at jumps and asymptotes
      g.strokeStyle = col; g.lineWidth = w || 2.2; g.setLineDash(dash || []); g.beginPath(); let on = false, py = null;
      for (let px = 0; px <= T.W; px += 1) { const y = f(T.ix(px)); const sy = T.Y(y);
        if (!isFinite(y) || Math.abs(sy) > 1e5 || (py != null && Math.abs(sy - py) > T.H * 1.5)) { on = false; py = null; continue; }
        if (on) g.lineTo(px, sy); else { g.moveTo(px, sy); on = true; } py = sy; }
      g.stroke(); g.setLineDash([]);
    };
    let drag = null;
    cv.onpointerdown = e => { drag = { x: e.clientX, y: e.clientY, cx: V.cx, cy: V.cy, moved: false }; cv.setPointerCapture(e.pointerId); };
    cv.onpointermove = e => { if (!drag) return; const dx = e.clientX - drag.x, dy = e.clientY - drag.y; if (Math.abs(dx) + Math.abs(dy) > 4) drag.moved = true; V.cx = drag.cx - dx * 2 * V.sx / W; V.cy = drag.cy + dy * 2 * V.sx / W; draw(); };
    cv.onpointerup = e => { const d = drag; drag = null; if (d && !d.moved && opts.click) { const r = cv.getBoundingClientRect(); opts.click(ix(e.clientX - r.left), iy(e.clientY - r.top)); draw(); } };
    cv.onwheel = e => { e.preventDefault(); const k = e.deltaY > 0 ? 1.15 : 1 / 1.15; V.sx = Math.min(500, Math.max(0.05, V.sx * k)); draw(); };
    const zb = document.createElement("div"); zb.className = "gl-zoom"; zb.innerHTML = `<button class="ot-btn" data-z="0.7">＋</button><button class="ot-btn" data-z="1.43">－</button><button class="ot-btn" data-z="0">⌂</button>`; host.appendChild(zb);
    zb.querySelectorAll("button").forEach(b => b.onclick = () => { const z = Number(b.dataset.z); if (z) V.sx = Math.min(500, Math.max(0.05, V.sx * z)); else Object.assign(V, { cx: 0, cy: 0, sx: 10 }, opts.view || {}); draw(); });
    new ResizeObserver(() => { if (cv.isConnected) draw(); }).observe(cv);
    return { draw, curve, V };
  };
  const slider = (k, label, min, max, step, val) => `<label class="gl-sl"><span>${label}</span><input type="range" data-k="${k}" min="${min}" max="${max}" step="${step}" value="${val}"><b data-v="${k}">${val}</b></label>`;
  const bindSliders = (box, S, redraw) => box.querySelectorAll("input[type=range]").forEach(r => r.oninput = () => { S[r.dataset.k] = Number(r.value); box.querySelector(`[data-v="${r.dataset.k}"]`).textContent = r.value; redraw(); });
  const fmtN = (v, d = 3) => +Number(v).toFixed(d);
  // ---------------------------------------------------------------- 1. transformations
  const transform = box => {
    const S = { a: 1, b: 1, c: 0, d: 0, f: "x^2" };
    box.innerHTML = `<div class="gl-ctl"><label class="gl-in"><span>f(x) =</span><select class="gl-pick">${Object.keys(GL_F).map(k => `<option value="${GL_F[k]}">${k}</option>`).join("")}<option value="">type your own…</option></select><input class="gl-own" placeholder="e.g. x^3 - 3x" hidden></label>
      ${slider("a", "a · vertical stretch", -4, 4, 0.1, 1)}${slider("b", "b · horizontal stretch", -4, 4, 0.1, 1)}${slider("c", "c · shift right", -6, 6, 0.1, 0)}${slider("d", "d · shift up", -6, 6, 0.1, 0)}</div>
      <div class="gl-eq"></div><div class="gl-host"></div><div class="gl-say ot-muted"></div>`;
    let f = fn(S.f);
    const P = plot(box.querySelector(".gl-host"), { view: { sx: 8 }, draw: (g, T) => {
      if (!f) return; P.curve(g, T, x => f({ x }), "rgba(160,160,160,.55)", 1.6, [5, 5]);
      P.curve(g, T, x => S.a * f({ x: S.b * (x - S.c) }) + S.d, css("--interactive-accent") || "#7c9cff", 2.6);
    } });
    const say = () => {
      box.querySelector(".gl-eq").innerHTML = GL_K(`y = ${fmtN(S.a)}\\,f\\big(${fmtN(S.b)}(x ${S.c >= 0 ? "-" : "+"} ${Math.abs(fmtN(S.c))})\\big) ${S.d >= 0 ? "+" : "-"} ${Math.abs(fmtN(S.d))}`) + ` <span class="ot-muted">dashed: y = f(x)</span>`;
      const t = [];
      if (S.b === 0) t.push("b = 0 squashes every x to 0: the graph becomes a horizontal line.");
      else { if (Math.abs(S.b) !== 1) t.push(`Stretch parallel to the x-axis, scale factor 1/${fmtN(Math.abs(S.b))} = ${fmtN(1 / Math.abs(S.b))}.`); if (S.b < 0) t.push("b < 0 also reflects in the y-axis."); }
      if (Math.abs(S.a) !== 1) t.push(`Stretch parallel to the y-axis, scale factor ${fmtN(Math.abs(S.a))}.`); if (S.a < 0) t.push("a < 0 reflects in the x-axis.");
      if (S.c || S.d) t.push(`Translation by the vector (${fmtN(S.c)}, ${fmtN(S.d)}).`);
      box.querySelector(".gl-say").textContent = t.length ? "In order: " + t.join(" ") : "No change yet: move a slider.";
    };
    bindSliders(box, S, () => { say(); P.draw(); });
    const pick = box.querySelector(".gl-pick"), own = box.querySelector(".gl-own");
    pick.onchange = () => { own.hidden = !!pick.value; if (pick.value) { f = fn(pick.value); P.draw(); } else own.focus(); };
    own.oninput = () => { const g2 = fn(own.value); own.classList.toggle("is-bad", !g2); if (g2) { f = g2; P.draw(); } };
    say();
  };
  // ---------------------------------------------------------------- 2. polar curves
  const polar = box => {
    const S = { a: 1, b: 3, tmax: 2 };
    box.innerHTML = `<div class="gl-ctl"><label class="gl-in"><span>r =</span><select class="gl-pick">${GL_POLAR.map(([n, e]) => `<option value="${e}">${n}: r = ${e}</option>`).join("")}</select><input class="gl-own" value="${GL_POLAR[0][1]}"></label>
      ${slider("a", "a", -3, 3, 0.1, 1)}${slider("b", "b", 1, 9, 1, 3)}${slider("tmax", "θ from 0 to (× π)", 0.1, 8, 0.1, 2)}<button class="ot-btn gl-anim">▶ Trace it</button></div>
      <div class="gl-host"></div><div class="gl-say ot-muted">Type θ as theta or θ. Negative r is drawn on the opposite side of the pole, as in the exam convention for these curves; areas use ½∫r² dθ.</div>`;
    let f = fn(GL_POLAR[0][1]), upto = null;
    const P = plot(box.querySelector(".gl-host"), { view: { sx: 3.5 }, draw: (g, T) => {
      if (!f) return; const tm = (upto == null ? S.tmax : upto) * Math.PI;
      g.strokeStyle = css("--interactive-accent") || "#7c9cff"; g.lineWidth = 2.4; g.beginPath(); let on = false, area = 0, prev = null;
      const n = Math.max(200, Math.round(tm * 300));
      for (let i = 0; i <= n; i++) { const t = tm * i / n, r = f({ theta: t, a: S.a, b: S.b }); if (!isFinite(r)) { on = false; continue; }
        if (prev != null) area += 0.5 * (r * r + prev * prev) / 2 * (tm / n); prev = r;
        const x = T.X(r * Math.cos(t)), y = T.Y(r * Math.sin(t)); if (on) g.lineTo(x, y); else { g.moveTo(x, y); on = true; } }
      g.stroke();
      const r = f({ theta: tm, a: S.a, b: S.b }); if (isFinite(r)) { g.fillStyle = "#f5c542"; g.beginPath(); g.arc(T.X(r * Math.cos(tm)), T.Y(r * Math.sin(tm)), 5, 0, 7); g.fill(); g.strokeStyle = "rgba(245,197,66,.5)"; g.lineWidth = 1; g.beginPath(); g.moveTo(T.X(0), T.Y(0)); g.lineTo(T.X(r * Math.cos(tm)), T.Y(r * Math.sin(tm))); g.stroke(); }
      box.querySelector(".gl-say").innerHTML = `θ = ${fmtN(tm / Math.PI, 2)}π · r = ${isFinite(r) ? fmtN(r) : "undefined"} · area swept ½∫r² dθ ≈ <b>${fmtN(area, 4)}</b>`;
    } });
    bindSliders(box, S, () => P.draw());
    const pick = box.querySelector(".gl-pick"), own = box.querySelector(".gl-own");
    pick.onchange = () => { own.value = pick.value; f = fn(own.value); P.draw(); };
    own.oninput = () => { const g2 = fn(own.value); own.classList.toggle("is-bad", !g2); if (g2) { f = g2; P.draw(); } };
    box.querySelector(".gl-anim").onclick = () => { upto = 0; const t0 = performance.now(); const go = () => { if (!box.isConnected) return; upto = Math.min(S.tmax, S.tmax * (performance.now() - t0) / 3000); P.draw(); if (upto < S.tmax) requestAnimationFrame(go); else upto = null; }; go(); };
  };
  // ---------------------------------------------------------------- 3. phase portraits
  const phase = box => {
    const S = { a: 0, b: 1, c: -1, d: -0.3, sys: 0 }; let paths = [];
    box.innerHTML = `<div class="gl-ctl"><label class="gl-in"><span>System</span><select class="gl-pick">${GL_PHASE.map(([n], i) => `<option value="${i}">${n}</option>`).join("")}</select></label>
      <div class="gl-lin">${slider("a", "a", -3, 3, 0.1, 0)}${slider("b", "b", -3, 3, 0.1, 1)}${slider("c", "c", -3, 3, 0.1, -1)}${slider("d", "d", -3, 3, 0.1, -0.3)}</div>
      <label class="gl-in gl-own2" hidden><span>x′ =</span><input class="gl-fx"><span>y′ =</span><input class="gl-fy"></label><button class="ot-btn gl-clr">Clear paths</button></div>
      <div class="gl-eq"></div><div class="gl-host"></div><div class="gl-say ot-muted">Tap the plane to start a trajectory there (it is drawn forwards and backwards in time).</div>`;
    let fx = null, fy = null;
    const F = (x, y) => S.sys ? [fx ? fx({ x, y }) : NaN, fy ? fy({ x, y }) : NaN] : [S.a * x + S.b * y, S.c * x + S.d * y];
    const traj = (x, y) => { const out = []; for (const dir of [1, -1]) { let p = [x, y]; const L = [p]; const h = 0.02 * dir;
      for (let i = 0; i < 1500; i++) { const k1 = F(p[0], p[1]), k2 = F(p[0] + h / 2 * k1[0], p[1] + h / 2 * k1[1]), k3 = F(p[0] + h / 2 * k2[0], p[1] + h / 2 * k2[1]), k4 = F(p[0] + h * k3[0], p[1] + h * k3[1]);
        p = [p[0] + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]), p[1] + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])]; if (!isFinite(p[0]) || Math.abs(p[0]) + Math.abs(p[1]) > 1e3) break; L.push(p); }
      out.push(dir > 0 ? L : L.reverse()); } return out[1].concat(out[0]); };
    const P = plot(box.querySelector(".gl-host"), { view: { sx: 4 }, click: (x, y) => paths.push(traj(x, y)), draw: (g, T) => {
      const n = 22, stp = T.W / n;
      g.strokeStyle = "rgba(150,150,170,.55)"; g.lineWidth = 1;
      for (let px = stp / 2; px < T.W; px += stp) for (let py = stp / 2; py < T.H; py += stp) { const x = T.ix(px), y = T.iy(py), [u, v] = F(x, y), m = Math.hypot(u, v); if (!m || !isFinite(m)) continue;
        const L = stp * 0.38, dx = L * u / m, dy = -L * v / m; g.beginPath(); g.moveTo(px - dx, py - dy); g.lineTo(px + dx, py + dy); const a = Math.atan2(dy, dx); g.lineTo(px + dx - 4 * Math.cos(a - 0.5), py + dy - 4 * Math.sin(a - 0.5)); g.moveTo(px + dx, py + dy); g.lineTo(px + dx - 4 * Math.cos(a + 0.5), py + dy - 4 * Math.sin(a + 0.5)); g.stroke(); }
      g.strokeStyle = css("--interactive-accent") || "#7c9cff"; g.lineWidth = 2.2;
      for (const L of paths) { g.beginPath(); L.forEach((p, i) => i ? g.lineTo(T.X(p[0]), T.Y(p[1])) : g.moveTo(T.X(p[0]), T.Y(p[1]))); g.stroke(); }
      if (!S.sys) { // eigenvector lines for real eigenvalues
        const tr = S.a + S.d, det = S.a * S.d - S.b * S.c, disc = tr * tr - 4 * det;
        if (disc > 1e-9) for (const l of [(tr + Math.sqrt(disc)) / 2, (tr - Math.sqrt(disc)) / 2]) { let v = Math.abs(S.b) > 1e-9 ? [S.b, l - S.a] : Math.abs(S.c) > 1e-9 ? [l - S.d, S.c] : (Math.abs(l - S.a) < 1e-9 ? [1, 0] : [0, 1]); const m = Math.hypot(...v); v = v.map(x => x / m * 100);
          g.strokeStyle = l > 0 ? "rgba(251,113,133,.7)" : "rgba(45,212,191,.7)"; g.setLineDash([6, 5]); g.lineWidth = 1.5; g.beginPath(); g.moveTo(T.X(-v[0]), T.Y(-v[1])); g.lineTo(T.X(v[0]), T.Y(v[1])); g.stroke(); g.setLineDash([]); }
      }
    } });
    const info = () => {
      const eq = box.querySelector(".gl-eq");
      if (S.sys) { eq.innerHTML = GL_K(`\\dot x = ${(fx ? box.querySelector(".gl-fx").value : "?")}, \\quad \\dot y = ${(fy ? box.querySelector(".gl-fy").value : "?")}`).replace(/\*/g, ""); return; }
      const tr = S.a + S.d, det = S.a * S.d - S.b * S.c, disc = tr * tr - 4 * det;
      const kind = Math.abs(det) < 1e-9 ? "degenerate (a line of fixed points)" : det < 0 ? "saddle point (unstable)" : Math.abs(tr) < 1e-9 ? "centre (closed orbits)" : disc < 0 ? (tr < 0 ? "stable spiral" : "unstable spiral") : (tr < 0 ? "stable node" : "unstable node");
      const ev = disc >= 0 ? `\\lambda = ${fmtN((tr + Math.sqrt(disc)) / 2)},\\ ${fmtN((tr - Math.sqrt(disc)) / 2)}` : `\\lambda = ${fmtN(tr / 2)} \\pm ${fmtN(Math.sqrt(-disc) / 2)}i`;
      eq.innerHTML = GL_K(`\\begin{pmatrix}\\dot x\\\\ \\dot y\\end{pmatrix} = \\begin{pmatrix}${fmtN(S.a)} & ${fmtN(S.b)}\\\\ ${fmtN(S.c)} & ${fmtN(S.d)}\\end{pmatrix}\\begin{pmatrix}x\\\\ y\\end{pmatrix}`) + `<span>${GL_K(`\\operatorname{tr} = ${fmtN(tr)},\\ \\det = ${fmtN(det)},\\ ${ev}`)}</span><b class="gl-kind">Origin: ${kind}</b>`;
    };
    bindSliders(box, S, () => { paths = []; info(); P.draw(); });
    const pick = box.querySelector(".gl-pick"), fxI = box.querySelector(".gl-fx"), fyI = box.querySelector(".gl-fy");
    const setSys = () => { const i = Number(pick.value), [, a, b] = GL_PHASE[i]; S.sys = i; box.querySelector(".gl-lin").hidden = !!i; box.querySelector(".gl-own2").hidden = !i; if (i) { fxI.value = a; fyI.value = b; fx = fn(a); fy = fn(b); } paths = []; info(); P.draw(); };
    pick.onchange = setSys; fxI.oninput = fyI.oninput = () => { fx = fn(fxI.value); fy = fn(fyI.value); paths = []; info(); P.draw(); };
    box.querySelector(".gl-clr").onclick = () => { paths = []; P.draw(); };
    for (const s of [[1, 1], [-1, -1], [2, -1], [-2, 1]]) paths.push(traj(...s)); info(); P.draw();
  };
  // ---------------------------------------------------------------- 4. distributions
  const dist = box => {
    const D = {
      bin: { name: "Binomial B(n, p)", disc: true, p: [["n", "n", 1, 100, 1, 20], ["p", "p", 0.01, 0.99, 0.01, 0.3]], f: (k, P) => k < 0 || k > P.n ? 0 : Math.exp(glLgam(P.n + 1) - glLgam(k + 1) - glLgam(P.n - k + 1) + k * Math.log(P.p) + (P.n - k) * Math.log(1 - P.p)), r: P => [0, P.n], mv: P => [P.n * P.p, P.n * P.p * (1 - P.p)] },
      poi: { name: "Poisson Po(λ)", disc: true, p: [["l", "λ", 0.1, 30, 0.1, 4]], f: (k, P) => k < 0 ? 0 : Math.exp(k * Math.log(P.l) - P.l - glLgam(k + 1)), r: P => [0, Math.ceil(P.l + 5 * Math.sqrt(P.l) + 5)], mv: P => [P.l, P.l] },
      geo: { name: "Geometric Geo(p)  (trials to first success)", disc: true, p: [["p", "p", 0.02, 0.98, 0.01, 0.25]], f: (k, P) => k < 1 ? 0 : Math.pow(1 - P.p, k - 1) * P.p, r: P => [1, Math.ceil(Math.log(0.002) / Math.log(1 - P.p)) + 1], mv: P => [1 / P.p, (1 - P.p) / P.p / P.p] },
      nor: { name: "Normal N(μ, σ²)", disc: false, p: [["m", "μ", -10, 10, 0.1, 0], ["s", "σ", 0.1, 6, 0.1, 1]], f: (x, P) => Math.exp(-0.5 * ((x - P.m) / P.s) ** 2) / (P.s * Math.sqrt(2 * Math.PI)), F: (x, P) => glPhi((x - P.m) / P.s), r: P => [P.m - 4 * P.s, P.m + 4 * P.s], mv: P => [P.m, P.s * P.s] },
      exp: { name: "Exponential Exp(λ)", disc: false, p: [["l", "λ", 0.1, 5, 0.1, 1]], f: (x, P) => x < 0 ? 0 : P.l * Math.exp(-P.l * x), F: (x, P) => x < 0 ? 0 : 1 - Math.exp(-P.l * x), r: P => [0, 6 / P.l], mv: P => [1 / P.l, 1 / P.l / P.l] },
      uni: { name: "Continuous uniform U(a, b)", disc: false, p: [["a", "a", -5, 5, 0.5, 0], ["b", "b", -4, 10, 0.5, 4]], f: (x, P) => P.b > P.a && x >= P.a && x <= P.b ? 1 / (P.b - P.a) : 0, F: (x, P) => P.b <= P.a ? NaN : Math.min(1, Math.max(0, (x - P.a) / (P.b - P.a))), r: P => [P.a - 1, Math.max(P.a, P.b) + 1], mv: P => [(P.a + P.b) / 2, (P.b - P.a) ** 2 / 12] },
    };
    let k = "bin"; const S = {};
    const build = () => {
      const d = D[k]; for (const [key, , , , , v] of d.p) if (S[key] == null) S[key] = v;
      box.innerHTML = `<div class="gl-ctl"><label class="gl-in"><span>X ~</span><select class="gl-pick">${Object.entries(D).map(([id, x]) => `<option value="${id}" ${id === k ? "selected" : ""}>${x.name}</option>`).join("")}</select></label>
        ${d.p.map(([key, lab, a, b, st]) => slider(key, lab, a, b, st, S[key])).join("")}
        <label class="gl-in"><span>P(</span><input class="gl-lo" value="${d.disc ? Math.round(d.mv(S)[0]) - 2 : fmtN(d.mv(S)[0] - Math.sqrt(d.mv(S)[1]), 2)}"><span>≤ X ≤</span><input class="gl-hi" value="${d.disc ? Math.round(d.mv(S)[0]) + 2 : fmtN(d.mv(S)[0] + Math.sqrt(d.mv(S)[1]), 2)}"><span>)</span></label></div>
        <div class="gl-eq"></div><div class="gl-host gl-dist"></div>`;
      const cv = document.createElement("canvas"); cv.className = "gl-cv"; box.querySelector(".gl-host").appendChild(cv);
      const draw = () => {
        const r = cv.getBoundingClientRect(), dpr = window.devicePixelRatio || 1, W = r.width, H = r.height; cv.width = W * dpr; cv.height = H * dpr; const g = cv.getContext("2d"); g.setTransform(dpr, 0, 0, dpr, 0, 0); g.clearRect(0, 0, W, H);
        const [x0, x1] = d.r(S), lo = Number(box.querySelector(".gl-lo").value), hi = Number(box.querySelector(".gl-hi").value), pad = 30;
        const X = x => pad + (x - x0 + (d.disc ? 0.5 : 0)) * (W - 2 * pad) / (x1 - x0 + (d.disc ? 1 : 0));
        let ymax = 0; const pts = []; if (d.disc) for (let i = x0; i <= x1; i++) { const p = d.f(i, S); pts.push([i, p]); ymax = Math.max(ymax, p); } else for (let i = 0; i <= 400; i++) { const x = x0 + (x1 - x0) * i / 400, p = d.f(x, S); pts.push([x, p]); ymax = Math.max(ymax, isFinite(p) ? p : 0); }
        const Y = y => H - pad - y * (H - 2 * pad) / (ymax * 1.1 || 1); const acc = css("--interactive-accent") || "#7c9cff";
        g.strokeStyle = "rgba(160,160,160,.6)"; g.beginPath(); g.moveTo(pad / 2, Y(0)); g.lineTo(W - pad / 2, Y(0)); g.stroke();
        g.fillStyle = css("--text-faint") || "#888"; g.font = "11px sans-serif"; const ticks = d.disc ? Math.max(1, Math.ceil((x1 - x0) / 12)) : null;
        let prob = 0;
        if (d.disc) { const bw = Math.max(1, (W - 2 * pad) / (x1 - x0 + 1) * 0.8); for (const [i, p] of pts) { const inR = i >= lo && i <= hi; if (inR) prob += p; g.fillStyle = inR ? acc : "rgba(150,150,170,.45)"; g.fillRect(X(i) - bw / 2, Y(p), bw, Y(0) - Y(p)); g.fillStyle = css("--text-faint") || "#888"; if ((i - x0) % ticks === 0) g.fillText(i, X(i) - 4, Y(0) + 14); } }
        else { g.fillStyle = acc + "55"; g.beginPath(); g.moveTo(X(Math.max(lo, x0)), Y(0)); for (const [x, p] of pts) if (x >= lo && x <= hi) g.lineTo(X(x), Y(p)); g.lineTo(X(Math.min(hi, x1)), Y(0)); g.closePath(); g.globalAlpha = .45; g.fill(); g.globalAlpha = 1;
          g.strokeStyle = acc; g.lineWidth = 2.4; g.beginPath(); pts.forEach(([x, p], i) => i ? g.lineTo(X(x), Y(p)) : g.moveTo(X(x), Y(p))); g.stroke();
          const st = (() => { const raw = (x1 - x0) / 8, q = Math.pow(10, Math.floor(Math.log10(raw))); return [1, 2, 5, 10].map(z => z * q).find(z => z >= raw); })(); g.fillStyle = css("--text-faint") || "#888";
          for (let x = Math.ceil(x0 / st) * st; x <= x1; x += st) g.fillText(+x.toFixed(4), X(x) - 6, Y(0) + 14);
          prob = hi >= lo ? d.F(hi, S) - d.F(lo, S) : 0; }
        const [m, v] = d.mv(S);
        box.querySelector(".gl-eq").innerHTML = `<b class="gl-kind">P(${fmtN(lo)} ≤ X ≤ ${fmtN(hi)}) = ${isFinite(prob) ? fmtN(prob, 4) : "–"}</b><span>${GL_K(`E(X) = ${fmtN(m)},\\quad \\operatorname{Var}(X) = ${fmtN(v)},\\quad \\sigma = ${fmtN(Math.sqrt(v))}`)}</span>`;
      };
      bindSliders(box, S, draw); box.querySelector(".gl-lo").oninput = box.querySelector(".gl-hi").oninput = draw;
      box.querySelector(".gl-pick").onchange = e => { k = e.target.value; build(); };
      new ResizeObserver(() => { if (cv.isConnected) draw(); }).observe(cv);
    };
    build();
  };
  const R = { transform, polar, phase, dist };
  const render = () => {
    root.innerHTML = o.mode ? "" : `<div class="gl-tabs">${MODES.map(([k, t]) => `<button class="ot-btn ${k === mode ? "is-main" : ""}" data-m="${k}">${t}</button>`).join("")}</div>`;
    const box = root.createDiv ? root.createDiv({ cls: "gl-box" }) : root.appendChild(Object.assign(document.createElement("div"), { className: "gl-box" }));
    R[mode](box);
    root.querySelectorAll("[data-m]").forEach(b => b.onclick = () => { mode = b.dataset.m; localStorage.setItem("oc-gl-mode", mode); render(); });
  };
  render();
}
