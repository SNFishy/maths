// Maths answer checking (works offline, no server). Loaded by other views with  await dv.view("_Scripts/mathcheck")
// and then used through window.ocMath. Also runs under node (module.exports) so the build can test every answer.
//   ocMath.parse(text)            -> expression tree (throws on nonsense)
//   ocMath.evalAt(tree, vars)     -> number (NaN outside the domain)
//   ocMath.fromTex(latex)         -> calculator text: \frac{1}{2}x^{2} -> ((1)/(2))*x^(2)
//   ocMath.check(answer, chk)     -> {ok, why}  chk: {t: "num"|"expr"|"eq"|"set"|"tuple"|"ineq"|"text", ...}
//   ocMath.inText(text, tex)      -> true when free text (working) contains a value equal to the LaTeX key
//   ocMath.toTex(text)            -> LaTeX preview of what you typed
(() => {
  const FN = ["arcsinh", "arccosh", "arctanh", "arsinh", "arcosh", "artanh", "asinh", "acosh", "atanh", "arcsin", "arccos", "arctan", "asin", "acos", "atan", "sinh", "cosh", "tanh", "sech", "csch", "coth",
    "cosec", "fact", "sin", "cos", "tan", "sec", "csc", "cot", "ln", "log", "exp", "sqrt", "abs", "floor", "ceil", "sgn", "cbrt"];
  const CONST = { pi: Math.PI, e: Math.E, inf: Infinity, infinity: Infinity };
  const GREEK = { "α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "epsilon", "θ": "theta", "λ": "lambda", "μ": "mu", "σ": "sigma", "φ": "phi", "ϕ": "phi", "ω": "omega", "τ": "tau", "ρ": "rho", "ψ": "psi", "ξ": "xi", "η": "eta", "κ": "kappa", "ν": "nu", "χ": "chi", "ζ": "zeta" };
  const NAMES = ["alpha", "beta", "gamma", "delta", "epsilon", "theta", "lambda", "mu", "sigma", "phi", "omega", "tau", "rho", "psi", "xi", "eta", "kappa", "nu", "chi", "zeta", "pi", "inf", "infinity"];
  const SUP = { "⁰": "0", "¹": "1", "²": "2", "³": "3", "⁴": "4", "⁵": "5", "⁶": "6", "⁷": "7", "⁸": "8", "⁹": "9", "⁻": "-", "⁺": "+", "ⁿ": "n", "½": "(1/2)", "¼": "(1/4)", "¾": "(3/4)", "⅓": "(1/3)", "⅔": "(2/3)" };

  // ------------------------------------------------------------------ text clean-up
  const norm = s => {
    s = String(s == null ? "" : s).replace(/[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺ⁿ]+/g, m => "^(" + [...m].map(c => SUP[c]).join("") + ")").replace(/[½¼¾⅓⅔]/g, m => SUP[m]).normalize("NFKC");
    s = s.replace(/[×·∙⋅]/g, "*").replace(/÷/g, "/").replace(/[−–—‒]/g, "-").replace(/π/g, "pi").replace(/∞/g, "inf").replace(/≤/g, "<=").replace(/≥/g, ">=").replace(/≠/g, "!=")
      .replace(/√\s*\(/g, "sqrt(").replace(/√\s*([0-9.]+|[a-zA-Z])/g, "sqrt($1)").replace(/∛\s*\(/g, "cbrt(").replace(/\*\*/g, "^");
    s = s.replace(/[αβγδεθλμσφϕωτρψξηκνχζ]/g, c => " " + GREEK[c] + " ");
    s = s.replace(/\bcosec\b/gi, "csc").replace(/\b(sin|cos|tan|sinh|cosh|tanh)\s*\^\s*\(?-1\)?/gi, "arc$1");
    return s.replace(/\s+/g, " ").trim();
  };

  // ------------------------------------------------------------------ tokenizer
  const tokenize = s => {
    const T = []; let i = 0;
    while (i < s.length) {
      const c = s[i];
      if (c === " ") { i++; continue; }
      let m = /^(\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+(?![a-zA-Z(]))?/.exec(s.slice(i));
      if (m) { T.push({ k: "n", v: parseFloat(m[0]) }); i += m[0].length; continue; }
      m = /^[a-zA-Z]+/.exec(s.slice(i));
      if (m) {   // split a run of letters into function names, Greek names and single-letter variables
        let w = m[0], j = 0;
        while (j < w.length) {
          const rest = w.slice(j).toLowerCase();
          const f = FN.find(x => rest.startsWith(x));
          if (f) { T.push({ k: "f", v: f === "csc" ? "csc" : f }); j += f.length; continue; }
          const g = NAMES.find(x => rest.startsWith(x));
          if (g) { T.push(g in CONST ? { k: "c", v: g } : { k: "v", v: g }); j += g.length; continue; }
          const ch = w[j];
          T.push(ch === "e" ? { k: "c", v: "e" } : { k: "v", v: ch }); j++;
        }
        i += w.length; continue;
      }
      if (c === "|") { T.push({ k: "|" }); i++; continue; }
      if ("+-*/^(),![]{}_".includes(c)) { T.push({ k: c === "[" || c === "{" ? "(" : c === "]" || c === "}" ? ")" : c }); i++; continue; }
      if (c === "'") { T.push({ k: "'" }); i++; continue; }
      throw new Error("Unexpected " + c);
    }
    return T;
  };

  // ------------------------------------------------------------------ parser (precedence climbing with implicit multiplication)
  const parse = text => {
    const T = tokenize(norm(text)); let p = 0, absDepth = 0;
    const peek = () => T[p], next = () => T[p++];
    const expect = k => { const t = next(); if (!t || t.k !== k) throw new Error("Expected " + k); return t; };
    const startsAtom = t => t && (t.k === "n" || t.k === "v" || t.k === "c" || t.k === "f" || t.k === "(" || (t.k === "|" && absDepth === 0));
    const expr = () => { let a = term(); while (peek() && (peek().k === "+" || peek().k === "-")) { const o = next().k; a = [o, a, term()]; } return a; };
    const term = () => { let a = unary(); for (;;) { const t = peek(); if (t && (t.k === "*" || t.k === "/")) { next(); a = [t.k, a, unary()]; } else if (startsAtom(t)) a = ["*", a, power()]; else break; } return a; };
    const unary = () => { const t = peek(); if (t && t.k === "-") { next(); return ["neg", unary()]; } if (t && t.k === "+") { next(); return unary(); } return power(); };
    const power = () => { let b = postfix(); if (peek() && peek().k === "^") { next(); const e = peek() && peek().k === "-" ? (next(), ["neg", power()]) : power(); return ["^", b, e]; } return b; };
    const postfix = () => { let a = atom(); while (peek() && peek().k === "!") { next(); a = ["fact", a]; } return a; };
    const fnArg = () => {   // sin x, sin 2x, sin(x), sin^2 x
      if (peek() && peek().k === "(") return atomParen();
      let a = power(); while (peek() && (peek().k === "v" || peek().k === "n" || peek().k === "c")) a = ["*", a, power()]; return a;
    };
    const atomParen = () => { expect("("); const e = expr(); if (peek() && peek().k === ",") { const items = [e]; while (peek() && peek().k === ",") { next(); items.push(expr()); } expect(")"); return ["tuple", ...items]; } expect(")"); return e; };
    const atom = () => {
      const t = next();
      if (!t) throw new Error("Unexpected end");
      if (t.k === "n") return ["n", t.v];
      if (t.k === "c") return ["c", t.v];
      if (t.k === "v") return ["v", t.v];
      if (t.k === "(") { p--; return atomParen(); }
      if (t.k === "|") { absDepth++; const e = expr(); expect("|"); absDepth--; return ["abs", e]; }
      if (t.k === "f") {
        let f = t.v, pw = null, base = null;
        if (f === "log" && peek() && peek().k === "_") { next(); const b = next(); if (!b || (b.k !== "n" && b.k !== "(")) throw new Error("log base"); base = b.k === "n" ? ["n", b.v] : (p--, atomParen()); }
        if (peek() && peek().k === "^") { next(); pw = peek() && peek().k === "-" ? (next(), ["neg", atom()]) : atom(); }
        if (pw && pw[0] === "neg" && pw[1][0] === "n" && pw[1][1] === 1 && /^(sin|cos|tan)h?$/.test(f)) { f = "arc" + f; pw = null; }
        let a = fnArg();
        if (f === "log" && a[0] === "tuple" && a.length === 3) { base = a[2]; a = a[1]; }
        let node = base ? ["logb", a, base] : [f, a];
        return pw ? ["^", node, pw] : node;
      }
      throw new Error("Unexpected " + t.k);
    };
    const e = expr();
    if (p < T.length) throw new Error("Couldn't read the end of the answer");
    return e;
  };

  // ------------------------------------------------------------------ evaluation
  const fact = n => { if (n < 0 || !Number.isInteger(n) || n > 170) return NaN; let r = 1; for (let i = 2; i <= n; i++) r *= i; return r; };
  const F = {
    sin: Math.sin, cos: Math.cos, tan: Math.tan, sec: x => 1 / Math.cos(x), csc: x => 1 / Math.sin(x), cosec: x => 1 / Math.sin(x), cot: x => 1 / Math.tan(x),
    arcsin: Math.asin, asin: Math.asin, arccos: Math.acos, acos: Math.acos, arctan: Math.atan, atan: Math.atan,
    sinh: Math.sinh, cosh: Math.cosh, tanh: Math.tanh, sech: x => 1 / Math.cosh(x), csch: x => 1 / Math.sinh(x), coth: x => 1 / Math.tanh(x),
    arsinh: Math.asinh, asinh: Math.asinh, arcsinh: Math.asinh, arcosh: Math.acosh, acosh: Math.acosh, arccosh: Math.acosh, artanh: Math.atanh, atanh: Math.atanh, arctanh: Math.atanh,
    ln: Math.log, log: x => Math.log10(x), exp: Math.exp, sqrt: Math.sqrt, cbrt: Math.cbrt, abs: Math.abs, floor: Math.floor, ceil: Math.ceil, sgn: Math.sign, fact
  };
  const pow = (a, b) => { if (a < 0 && !Number.isInteger(b)) { for (const q of [3, 5, 7]) { const n = b * q; if (Math.abs(n - Math.round(n)) < 1e-9) { const r = Math.pow(-a, b); return Math.round(n) % 2 ? -r : r; } } return NaN; } return Math.pow(a, b); };
  const evalAt = (e, V) => {
    switch (e[0]) {
      case "n": return e[1];
      case "c": return CONST[e[1]];
      case "v": return V && e[1] in V ? V[e[1]] : NaN;
      case "+": return evalAt(e[1], V) + evalAt(e[2], V);
      case "-": return evalAt(e[1], V) - evalAt(e[2], V);
      case "*": return evalAt(e[1], V) * evalAt(e[2], V);
      case "/": return evalAt(e[1], V) / evalAt(e[2], V);
      case "^": return pow(evalAt(e[1], V), evalAt(e[2], V));
      case "neg": return -evalAt(e[1], V);
      case "logb": return Math.log(evalAt(e[1], V)) / Math.log(evalAt(e[2], V));
      case "tuple": return NaN;
      default: return F[e[0]] ? F[e[0]](evalAt(e[1], V)) : NaN;
    }
  };
  const varsOf = (e, S = new Set()) => { if (e[0] === "v") S.add(e[1]); else if (e[0] !== "n" && e[0] !== "c") for (const x of e.slice(1)) if (Array.isArray(x)) varsOf(x, S); return S; };
  const close = (a, b, rel) => isFinite(a) && isFinite(b) && Math.abs(a - b) <= (rel || 1e-7) * Math.max(1, Math.abs(a), Math.abs(b));

  // seeded random so the same answer always gets the same verdict
  const rnd = seed => () => { seed = (seed * 1664525 + 1013904223) % 4294967296; return seed / 4294967296; };
  const samples = (names, n, seed) => { const r = rnd(seed || 12345), out = [];
    for (let k = 0; k < n; k++) { const V = {}; for (const v of names) V[v] = k % 3 === 2 ? -(0.3 + 2.4 * r()) : 0.3 + 2.4 * r(); if (k % 5 === 4) for (const v of names) V[v] = 3 + 4 * r(); out.push(V); } return out; };

  // ------------------------------------------------------------------ equivalence
  const sigfigs = s => { const m = String(s).replace(/^[-+]/, "").match(/^(\d*)\.?(\d*)$/); if (!m) return 99; const d = (m[1] + m[2]).replace(/^0+/, ""); return d.length; };
  const isDecimalLiteral = s => /^\s*[-+]?(\d+\.\d*|\.\d+|\d+)\s*$/.test(s);
  // a: student's text (already one candidate), key: tree or number. opts: {tol, c (constant allowed), sf (minimum sig figs for a decimal answer)}
  const equivTrees = (A, B, opts) => {
    opts = opts || {};
    const names = [...new Set([...varsOf(A), ...varsOf(B)])];
    if (!names.length) {
      const a = evalAt(A, {}), b = evalAt(B, {});
      if (!isFinite(b)) return a === b;
      return close(a, b, opts.tol || 1e-7);
    }
    const P = samples(names, 14, 7 + names.length), rw = rnd(99 + names.length);
    for (let k = 0; k < 40; k++) { const V = {}; for (const v of names) V[v] = (k % 2 ? -1 : 1) * (1 + (k < 20 ? 9 : 60) * rw()); P.push(V); }   // wider points for answers like ln(x - 6)
    let good = 0, base = null;
    for (const V of P) {
      if (good >= 8) break;
      let a = evalAt(A, V), b = evalAt(B, V);
      if (!isFinite(a) || !isFinite(b)) { if (isFinite(a) !== isFinite(b) && isFinite(b)) return false; continue; }
      if (opts.c) { if (base == null) { base = a - b; continue; } a -= base; }
      if (!close(a, b, opts.tol || 1e-6)) return false;
      good++;
    }
    return good >= 3;
  };
  const numMatch = (txt, v, opts) => {   // a number typed by the student against the exact value v
    let A; try { A = parse(txt); } catch (e) { return false; }
    if (varsOf(A).size) return false;
    const a = evalAt(A, {});
    if (close(a, v, 1e-7)) return true;
    if (opts && opts.tol && Math.abs(a - v) <= opts.tol * Math.max(Math.abs(v), 1e-12)) return true;
    if (isDecimalLiteral(txt)) {      // a rounded decimal: right to the figures given (3 s.f. or more), or to the d.p. asked for
      const dec = (String(txt).split(".")[1] || "").length, sf = sigfigs(txt.trim());
      const half = 0.5 * Math.pow(10, -dec) * 1.0001;
      if (Math.abs(a - v) <= half && (sf >= (opts && opts.sf || 3) || (opts && opts.dp != null && dec >= opts.dp) || Math.abs(v) >= Math.pow(10, sf - 1))) return true;
    }
    return false;
  };

  // ------------------------------------------------------------------ LaTeX -> calculator text
  const brace = (s, i) => { // s[i] === "{" -> [content, index after]
    let d = 0, j = i;
    for (; j < s.length; j++) { if (s[j] === "{") d++; else if (s[j] === "}") { d--; if (!d) break; } }
    return [s.slice(i + 1, j), j + 1];
  };
  const arg = (s, i) => { while (s[i] === " ") i++; if (s[i] === "{") return brace(s, i); if (s[i] === "\\") { const m = /^\\[a-zA-Z]+/.exec(s.slice(i)); return [m[0], i + m[0].length]; } return [s[i] || "", i + 1]; };
  const fromTex = tex => {
    let s = String(tex).replace(/\$/g, "").replace(/\\left|\\right|\\displaystyle|\\,|\\;|\\:|\\!|\\quad|\\qquad|\\big|\\Big|\\bigg/g, " ").replace(/\\(?:text|mathrm|operatorname|mathit|mathbf|rm)\s*\{([^{}]*)\}/g, " $1 ");
    s = s.replace(/\\dfrac|\\tfrac/g, "\\frac").replace(/\\cdot|\\times/g, "*").replace(/\\div/g, "/").replace(/\\pi/g, " pi ").replace(/\\infty/g, " inf ").replace(/\\le(q)?\b/g, "<=").replace(/\\ge(q)?\b/g, ">=").replace(/\\lt\b/g, "<").replace(/\\gt\b/g, ">")
      .replace(/\\(sin|cos|tan|sec|csc|cot|sinh|cosh|tanh|ln|log|exp|arcsin|arccos|arctan)(?![a-zA-Z])/g, " $1 ").replace(/\\cosec\b/g, " csc ").replace(/\\(alpha|beta|gamma|delta|epsilon|theta|lambda|mu|sigma|phi|omega|tau|rho|psi|xi|eta|kappa|nu|chi|zeta)\b/g, " $1 ")
      .replace(/\\varepsilon/g, " epsilon ").replace(/\\varphi/g, " phi ").replace(/\\mathrm\{e\}|\\e\b/g, " e ").replace(/\\lvert|\\rvert|\\vert|\\mid/g, "|").replace(/\\\{|\\\}/g, " ").replace(/&/g, ",").replace(/\\\\/g, ";");
    let out = "", i = 0;
    while (i < s.length) {
      if (s.startsWith("\\frac", i)) { const [a, j] = arg(s, i + 5); const [b, k] = arg(s, j); out += `((${fromTex(a)})/(${fromTex(b)}))`; i = k; continue; }
      if (s.startsWith("\\binom", i)) { const [a, j] = arg(s, i + 6); const [b, k] = arg(s, j); out += `(fact(${fromTex(a)})/(fact(${fromTex(b)})*fact((${fromTex(a)})-(${fromTex(b)}))))`; i = k; continue; }
      if (s.startsWith("\\sqrt", i)) { let j = i + 5, n = null; if (s[j] === "[") { const e = s.indexOf("]", j); n = s.slice(j + 1, e); j = e + 1; } const [a, k] = arg(s, j); out += n ? `((${fromTex(a)})^(1/(${n})))` : `sqrt(${fromTex(a)})`; i = k; continue; }
      if (s[i] === "^" || s[i] === "_") { const [a, j] = arg(s, i + 1); out += s[i] === "^" ? `^(${fromTex(a)})` : (/\blog\s*$/.test(out) ? `_(${fromTex(a)})` : ""); i = j; continue; }
      if (s.startsWith("\\begin{", i)) { const e = s.indexOf("}", i); i = e + 1; out += "("; continue; }
      if (s.startsWith("\\end{", i)) { const e = s.indexOf("}", i); i = e + 1; out += ")"; continue; }
      if (s[i] === "{") { const [a, j] = brace(s, i); out += `(${fromTex(a)})`; i = j; continue; }
      if (s[i] === "\\") { const m = /^\\[a-zA-Z]+/.exec(s.slice(i)); i += m ? m[0].length : 1; out += " "; continue; }
      out += s[i]; i++;
    }
    return out.replace(/\s+/g, " ").trim();
  };

  // ------------------------------------------------------------------ answers: split a typed answer into pieces
  const stripLhs = s => { // "y = 3x+1" -> "3x+1";  "x = 2 or x = 5" handled by pieces()
    const parts = String(s).split(/(?<![<>!])=(?!=)/);
    return parts[parts.length - 1];
  };
  const pieces = s => String(s).split(/\s*(?:;|\bor\b|\band\b|\n)\s*|,(?![^()]*\))/i).map(x => x.trim()).filter(Boolean);
  // strip one pair of brackets round the whole answer: "{1, 2}" -> "1, 2"; "(3, 4)" only for a tuple
  const unwrap = (a, round) => {
    a = a.trim(); const o = a[0], cl = { "[": "]", "{": "}", "(": ")" }[o];
    if (!cl || (o === "(" && !round) || a[a.length - 1] !== cl) return a;
    let d = 0; for (let i = 0; i < a.length; i++) { if ("[{(".includes(a[i])) d++; else if ("]})".includes(a[i])) { d--; if (!d && i < a.length - 1) return a; } }
    return a.slice(1, -1);
  };
  const tryParse = s => { try { return parse(s); } catch (e) { return null; } };

  // inequalities: "x < -1 or x > 3", "-2 <= x < 5", "x ∈ (1, 4)"
  const ineqPred = (txt, v) => {
    const t = norm(txt).replace(/\bx\s*(?:∈|in)\s*/g, "");
    const ors = t.split(/\bor\b|∪|\bu\b|,(?![^()[\]]*[)\]])/i).map(x => x.trim()).filter(Boolean);
    const preds = ors.map(part => {
      const ands = part.split(/\band\b|∩/i).map(x => x.trim()).filter(Boolean);
      const ps = ands.map(a => {
        const iv = /^([([])\s*([^,]+?)\s*,\s*([^,]+?)\s*([)\]])$/.exec(a);
        if (iv) { const lo = evalAt(parse(iv[2]), {}), hi = evalAt(parse(iv[3]), {}); return x => (iv[1] === "[" ? x >= lo : x > lo) && (iv[4] === "]" ? x <= hi : x < hi); }
        const bits = a.split(/(<=|>=|<|>)/).map(x => x.trim());
        if (bits.length < 3) throw new Error("not an inequality");
        const sides = [], ops = [];
        bits.forEach((b, i) => (i % 2 ? ops : sides).push(b));
        const T = sides.map(sd => parse(sd));
        return x => ops.every((op, i) => { const L = evalAt(T[i], { [v]: x }), R = evalAt(T[i + 1], { [v]: x }); return op === "<" ? L < R : op === ">" ? L > R : op === "<=" ? L <= R + 1e-12 : L >= R - 1e-12; });
      });
      return x => ps.every(f => f(x));
    });
    return x => preds.some(f => f(x));
  };
  const ineqSame = (a, b, v, pts) => {
    let A, B; try { A = ineqPred(a, v); B = ineqPred(b, v); } catch (e) { return false; }
    for (let x = -60; x <= 60; x += 0.0625) if (A(x) !== B(x)) return false;
    for (const x of pts || []) for (const d of [0, 1e-9, -1e-9]) if (A(x + d) !== B(x + d)) return false;
    return true;
  };

  // ------------------------------------------------------------------ complex numbers: a + bi, (2 + i)(1 - 3i), 1/(1 + i), sqrt(-4)
  const evalC = e => {
    const C = (a, b) => [a, b], add = (p, q) => C(p[0] + q[0], p[1] + q[1]), mul = (p, q) => C(p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0]);
    const div = (p, q) => { const d = q[0] * q[0] + q[1] * q[1]; return C((p[0] * q[0] + p[1] * q[1]) / d, (p[1] * q[0] - p[0] * q[1]) / d); };
    switch (e[0]) {
      case "n": return C(e[1], 0);
      case "c": return C(CONST[e[1]], 0);
      case "v": if (e[1] === "i" || e[1] === "j") return C(0, 1); return C(NaN, NaN);
      case "+": return add(evalC(e[1]), evalC(e[2]));
      case "-": { const q = evalC(e[2]); return add(evalC(e[1]), C(-q[0], -q[1])); }
      case "*": return mul(evalC(e[1]), evalC(e[2]));
      case "/": return div(evalC(e[1]), evalC(e[2]));
      case "neg": { const q = evalC(e[1]); return C(-q[0], -q[1]); }
      case "^": { const b = evalC(e[1]), x = evalC(e[2]); if (x[1] || !Number.isInteger(x[0])) { if (!b[1] && b[0] > 0) { const lb = Math.log(b[0]), m = Math.exp(x[0] * lb); return C(m * Math.cos(x[1] * lb), m * Math.sin(x[1] * lb)); } return C(NaN, NaN); }
        let rr = C(1, 0); for (let k = 0; k < Math.abs(x[0]); k++) rr = mul(rr, b); return x[0] < 0 ? div(C(1, 0), rr) : rr; }
      case "sqrt": { const q = evalC(e[1]); if (!q[1]) return q[0] >= 0 ? C(Math.sqrt(q[0]), 0) : C(0, Math.sqrt(-q[0])); const m = Math.hypot(q[0], q[1]); return C(Math.sqrt((m + q[0]) / 2), Math.sign(q[1]) * Math.sqrt((m - q[0]) / 2)); }
      case "exp": { const q = evalC(e[1]); const m = Math.exp(q[0]); return C(m * Math.cos(q[1]), m * Math.sin(q[1])); }
      case "abs": { const q = evalC(e[1]); return C(Math.hypot(q[0], q[1]), 0); }
      default: { const q = evalC(e[1]); if (q[1]) return C(NaN, NaN); return C(F[e[0]] ? F[e[0]](q[0]) : NaN, 0); }
    }
  };
  const cplxOf = s => { const T = parse(String(s).replace(/\bcis\b/g, "")); return evalC(T); };

  // ------------------------------------------------------------------ check one typed answer box against a key
  // chk: {t:"num", v, tol?, dp?} · {t:"expr", e, c?} · {t:"eq", e: "lhs-rhs"} · {t:"set", items:[chk]} · {t:"tuple", items:[chk]} · {t:"ineq", e, v, pts} · {t:"text", alts}
  const check = (ans, chk) => {
    const a = String(ans == null ? "" : ans).trim();
    if (!a) return { ok: false, why: "No answer" };
    try {
      switch (chk.t) {
        case "num": { const s = stripLhs(a).replace(/\s*(?:units?|cm|m|kg|s|N|J|W|°|degrees|rad|m\/s|ms\^?-1)\s*\^?\d*$/i, "").trim(); return { ok: numMatch(s, chk.v, chk), why: "" }; }
        case "expr": { const A = tryParse(stripLhs(a).replace(/\+\s*(?:c|C|k|const)\s*$/, "")); const B = parse(chk.e); return { ok: !!A && equivTrees(A, B, { c: chk.c, tol: chk.tol }), why: A ? "" : "Couldn't read that expression" }; }
        case "eq": { // equation: same up to a non-zero multiple
          const sides = a.split(/(?<![<>!])=(?!=)/); if (sides.length !== 2) return { ok: false, why: "Write it as an equation with =" };
          const A = parse(`(${sides[0]})-(${sides[1]})`), B = parse(chk.e), names = [...new Set([...varsOf(A), ...varsOf(B)])];
          let k = null, good = 0;
          for (const V of samples(names, 16, 99)) { const x = evalAt(A, V), y = evalAt(B, V); if (!isFinite(x) || !isFinite(y)) continue; if (Math.abs(y) < 1e-9) { if (Math.abs(x) > 1e-6) return { ok: false }; continue; } const r = x / y; if (k == null) k = r; else if (!close(r, k, 1e-6)) return { ok: false }; good++; }
          return { ok: good >= 3 && k != null && Math.abs(k) > 1e-12 };
        }
        case "set": case "tuple": {
          let P = unwrap(a, chk.t === "tuple");
          P = chk.t === "tuple" ? P.split(/,(?![^()]*\))|;/).map(x => stripLhs(x.trim())).filter(Boolean) : pieces(P).map(stripLhs);
          if (chk.t === "tuple" && P.length === 1 && /\s/.test(P[0].trim())) P = P[0].trim().split(/\s+/);
          if (P.length !== chk.items.length) return { ok: false, why: `Expected ${chk.items.length} value${chk.items.length > 1 ? "s" : ""}` };
          if (chk.t === "tuple") return { ok: chk.items.every((c, i) => check(P[i], c).ok) };
          const used = new Set();
          return { ok: chk.items.every(c => { const j = P.findIndex((x, i) => !used.has(i) && check(x, c).ok); if (j < 0) return false; used.add(j); return true; }) };
        }
        case "dir": { // a vector in the same direction as the key (any non-zero multiple): eigenvectors, normals
          let P = unwrap(a, true).split(/,(?![^()]*\))|;/).map(x => x.trim()).filter(Boolean);
          if (P.length === 1 && /\s/.test(P[0])) P = P[0].split(/\s+/);
          if (P.length !== chk.v.length) return { ok: false, why: `Expected ${chk.v.length} components` };
          const u = P.map(x => evalAt(parse(x), {})); if (u.some(z => !isFinite(z)) || u.every(z => Math.abs(z) < 1e-12)) return { ok: false };
          let kk = null; for (let i = 0; i < u.length; i++) { const w = chk.v[i]; if (Math.abs(w) < 1e-12) { if (Math.abs(u[i]) > 1e-9) return { ok: false }; continue; } const q = u[i] / w; if (kk == null) kk = q; else if (!close(q, kk, 1e-6)) return { ok: false }; }
          return { ok: kk != null && Math.abs(kk) > 1e-12 };
        }
        case "ineq": return { ok: ineqSame(a, chk.e, chk.v || "x", chk.pts) };
        case "cplx": { const z = cplxOf(stripLhs(a)); return { ok: close(z[0], chk.re, chk.tol || 1e-6) && close(z[1], chk.im, chk.tol || 1e-6) }; }
        case "cset": { const P = pieces(a).map(stripLhs); if (P.length !== chk.items.length) return { ok: false, why: `Expected ${chk.items.length} values` };
          const used = new Set(); return { ok: chk.items.every(c => { const j = P.findIndex((x, i) => { if (used.has(i)) return false; try { const z = cplxOf(x); return close(z[0], c.re, chk.tol || 1e-6) && close(z[1], c.im, chk.tol || 1e-6); } catch (e) { return false; } }); if (j < 0) return false; used.add(j); return true; }) }; }
        case "mat": { const flat = a.replace(/[\[\]{}]/g, " ").trim(); let nums = flat.split(/[,;](?![^()]*\))/).map(x => x.trim()).filter(Boolean); if (nums.length === 1 || /;/.test(flat) && !/,/.test(flat)) nums = flat.split(/[;]|\s+(?![^()]*\))/).map(x => x.trim()).filter(Boolean); const want = chk.rows.flat(); if (nums.length !== want.length) return { ok: false, why: `Expected ${want.length} entries` };
          return { ok: want.every((w, i) => numMatch(nums[i], w, {})) }; }
        case "text": { const n = x => String(x).toLowerCase().replace(/[^a-z0-9]+/g, " ").trim(); return { ok: (chk.alts || []).some(x => n(a) === n(x) || (n(x).length > 3 && n(a).includes(n(x)))) }; }
      }
    } catch (e) { return { ok: false, why: e.message }; }
    return { ok: false };
  };

  // ------------------------------------------------------------------ free text (working in a paper answer box) against a LaTeX mark point
  // Pulls the maths out of the mark point ($...$), takes the value after the last "=" of each piece, and looks for an equal value in the working.
  const keysOfPoint = pt => {
    const M = [...String(pt).matchAll(/\$([^$]+)\$/g)].map(m => m[1]);
    const keys = [];
    for (const m of M) {
      if (/\\(?:Rightarrow|implies|therefore)|\\text\{|\\quad/.test(m) && !/=/.test(m)) continue;
      for (const bit of m.split(/\\quad|,\s*(?![^{}]*\})|\\text\{\s*(?:or|and)\s*\}/)) {
        const sides = bit.split(/(?<![<>\\])=|\\approx/);
        const rhs = sides[sides.length - 1];
        const s = fromTex(rhs);
        if (!s || /[<>]/.test(s)) continue;
        const T = tryParse(s);
        if (T && T[0] !== "tuple" && T[0] !== "v") keys.push({ T, tex: rhs });
      }
    }
    return keys;
  };
  const candidates = text => {
    const out = [];
    for (const line of String(text).split(/\n|;|\bso\b|\bthen\b|\bhence\b|\btherefore\b|∴|⇒|=>/i)) {
      const sides = line.split(/(?<![<>!])=(?!=)|≈/);
      for (const s0 of sides) for (const s1 of s0.split(/,(?![^()]*\))|\bor\b|\band\b/i)) {
        const s = s1.replace(/^[^0-9a-zA-Z(√πθ|-]+/, "").replace(/\b(?:units?|cm|kg|ms-1|m\/s)\b\s*$/i, "").trim();
        if (!s || s.length > 120) continue;
        const T = tryParse(s); if (T) out.push({ T, s });
        const m = s.match(/-?\d+(?:\.\d+)?(?:\s*\/\s*\d+)?/g); if (m) for (const x of m) { const t = tryParse(x); if (t) out.push({ T: t, s: x }); }
      }
    }
    return out;
  };
  const inText = (text, ptKeys) => {
    const C = candidates(text);
    return ptKeys.some(k => C.some(c => { const nv = !varsOf(k.T).size && !varsOf(c.T).size; return nv ? numMatch(c.s, evalAt(k.T, {}), { sf: 3 }) : equivTrees(c.T, k.T, { c: false }); }));
  };

  // ------------------------------------------------------------------ LaTeX preview of a typed answer
  const toTex = text => {
    const P = (e, parent) => {
      const w = (s, need) => need ? `\\left(${s}\\right)` : s;
      switch (e[0]) {
        case "n": return String(+e[1].toPrecision(12));
        case "c": return e[1] === "pi" ? "\\pi" : e[1] === "inf" || e[1] === "infinity" ? "\\infty" : "e";
        case "v": return /^(alpha|beta|gamma|delta|epsilon|theta|lambda|mu|sigma|phi|omega|tau|rho|psi|xi|eta|kappa|nu|chi|zeta)$/.test(e[1]) ? "\\" + e[1] : e[1];
        case "+": return w(`${P(e[1], "+")} + ${P(e[2], "+")}`, parent === "^" || parent === "*" || parent === "neg");
        case "-": return w(`${P(e[1], "+")} - ${P(e[2], "-")}`, parent === "^" || parent === "*" || parent === "-" || parent === "neg");
        case "*": { const L = P(e[1], "*"), R = P(e[2], "*"); return /^[0-9.]/.test(R) || e[2][0] === "neg" ? `${L} \\times ${R}` : `${L}${/^[a-zA-Z\\]/.test(R) && /[a-zA-Z]$/.test(L) ? "\\," : ""}${R}`; }
        case "/": return `\\frac{${P(e[1])}}{${P(e[2])}}`;
        case "^": return `${e[1][0] === "n" || e[1][0] === "v" || e[1][0] === "c" ? P(e[1]) : `\\left(${P(e[1])}\\right)`}^{${P(e[2])}}`;
        case "neg": return w(`-${P(e[1], "neg")}`, parent === "^" || parent === "*");
        case "sqrt": return `\\sqrt{${P(e[1])}}`;
        case "abs": return `\\left|${P(e[1])}\\right|`;
        case "fact": return `${P(e[1], "^")}!`;
        case "logb": return `\\log_{${P(e[2])}}\\left(${P(e[1])}\\right)`;
        case "tuple": return `\\left(${e.slice(1).map(x => P(x)).join(", ")}\\right)`;
        default: return `\\${/^(arcsinh|arccosh|arctanh|arsinh|arcosh|artanh|asin|acos|atan|asinh|acosh|atanh|sech|csch|coth|cbrt|floor|ceil|sgn|fact)$/.test(e[0]) ? `operatorname{${e[0]}}` : e[0]}\\left(${P(e[1])}\\right)`;
      }
    };
    try { return text.split(/(<=|>=|<|>|=)/).map((x, i) => i % 2 ? ({ "<=": "\\le", ">=": "\\ge" }[x] || x) : x.trim() ? pieces(x).map(y => P(parse(y))).join(",\\ ") : "").join(" "); } catch (e) { return null; }
  };


  // ------------------------------------------------------------------ why was it wrong? common slips, checked against the key
  const diagnose = (ans, chk, q) => {
    const a = String(ans == null ? "" : ans).trim(); if (!a || !chk) return "";
    const Q = String(q || "");
    const R = (x, y, rel) => close(x, y, rel || 1e-6);
    const numHint = (u, v) => {
      if (!isFinite(u) || !isFinite(v)) return "";
      if (Math.abs(v) > 1e-12 && R(u, -v)) return "Sign error: your answer has the right size but the wrong sign.";
      if (R(u, v * 180 / Math.PI, 1e-3)) return "Your answer is in degrees; this one needs radians.";
      if (R(u, v * Math.PI / 180, 1e-3)) return "Your answer looks like radians; this one needs degrees.";
      if (Math.abs(v) > 1e-12 && R(u, 1 / v)) return "That's the reciprocal of the answer: check which way up the fraction goes.";
      for (const k of [2, 3, 4]) { if (R(u, v * k)) return `Your answer is ${k} times too big: check for a missing 1/${k} (e.g. ½ in a formula, or dividing by the new power).`; if (R(u, v / k)) return `Your answer is ${k} times too small: check for a missing factor of ${k} (e.g. the chain rule factor, or a coefficient).`; }
      for (const k of [10, 100, 1000]) if (R(u, v * k) || R(u, v / k)) return "Off by a power of 10: check units or the decimal point.";
      if (Math.abs(v) > 1e-12 && R(u, v * v)) return "You've squared the answer: did you forget a square root?";
      if (v > 0 && R(u, Math.sqrt(v))) return "That's the square root of the answer: did you forget to square?";
      if (Math.abs(v) > 1e-9 && Math.abs(u - v) / Math.abs(v) < 0.02) return "Very close: you've probably rounded too early. Keep full accuracy until the last step and give 3 s.f.";
      if (Math.abs(u - v) === 1 || Math.abs(Math.abs(u - v) - 1) < 1e-9) return "Off by one: check the number of terms or the end points.";
      return "";
    };
    try {
      switch (chk.t) {
        case "num": { const s = stripLhs(a).replace(/\s*(?:units?|cm|m|kg|s|N|J|W|°|degrees|rad)\s*$/i, ""); const T = tryParse(s); if (!T) return "Couldn't read that as a number."; return numHint(evalAt(T, {}), chk.v); }
        case "expr": {
          const A = tryParse(stripLhs(a).replace(/\+\s*(?:c|C|k|const)\s*$/, "")), B = parse(chk.e); if (!A) return "Couldn't read that expression: check brackets and use * for multiplication if needed.";
          const names = [...new Set([...varsOf(A), ...varsOf(B)])]; const pts = samples(names, 24, 7);
          let neg = 0, ratio = null, rOK = 0, diff = null, dOK = 0, n = 0;
          for (const V of pts) { const x = evalAt(A, V), y = evalAt(B, V); if (!isFinite(x) || !isFinite(y)) continue; n++;
            if (R(x, -y)) neg++;
            if (Math.abs(y) > 1e-9) { const r = x / y; if (ratio == null) ratio = r; if (R(r, ratio)) rOK++; }
            const d = x - y; if (diff == null) diff = d; if (R(d, diff)) dOK++; }
          if (n >= 4) {
            if (neg === n) return "Sign error: your expression is the negative of the answer.";
            if (rOK === n && ratio != null && !R(ratio, 1)) { const k = Math.round(ratio * 1000) / 1000; return `Your answer is ${k} times the correct one: check a constant factor (chain rule, a coefficient, or dividing by the new power).`; }
            if (dOK === n && diff != null && Math.abs(diff) > 1e-9) return /integrat|∫|\\int/i.test(Q) ? "Your answer differs from the key by a constant only, which is fine for an indefinite integral; check the question doesn't fix the constant." : "Your answer is off by a constant: check the constant term.";
          }
          if (/integrat|∫|\\int/i.test(Q) && !/\+\s*(c|C|k|const)\b/.test(a) && !/\\int_|∫_|\bfrom\b|definite/i.test(Q)) return "Not quite, and remember the + c for an indefinite integral.";
          if (/\bdeg|°/.test(a) || (/\b(sin|cos|tan)\b/.test(a) && /\d{2,3}\b/.test(a))) return "Check you're working in radians for calculus.";
          return "";
        }
        case "set": case "tuple": { const P = pieces(a).map(stripLhs); const got = chk.items.filter(c => P.some(x => { try { return check(x, c).ok; } catch (e) { return false; } })).length;
          if (got && got < chk.items.length) return `${got} of ${chk.items.length} values are right: look for a missing solution (e.g. the other root, or another angle in the range).`;
          if (got === chk.items.length && P.length > chk.items.length) return "You have all the right values plus extra ones: reject solutions outside the range or that make a log/denominator invalid.";
          if (chk.t === "tuple" && got === chk.items.length) return "Right values, wrong order.";
          return ""; }
        case "cplx": { const z = cplxOf(stripLhs(a)); if (R(z[0], chk.re) && R(z[1], -chk.im)) return "You've given the complex conjugate: check the sign of the imaginary part."; if (R(z[0], -chk.re) && R(z[1], -chk.im)) return "Sign error: that's the negative of the answer."; if (R(z[0], chk.im) && R(z[1], chk.re)) return "Real and imaginary parts are swapped."; return ""; }
        case "mat": { const flat = a.replace(/[\[\]{}]/g, " ").trim(); const nums = flat.split(/[,;\s]+/).filter(Boolean).map(x => evalAt(parse(x), {})); const R0 = chk.rows; if (nums.length === R0.flat().length) { const T = R0[0].map((_, j) => R0.map(r => r[j])).flat(); if (T.every((w, i) => R(nums[i], w))) return "That's the transpose: check rows vs columns (and the order of a matrix product)."; if (R0.flat().every((w, i) => R(nums[i], -w))) return "Sign error throughout."; } return ""; }
        case "ineq": return /</.test(a) !== /</.test(String(chk.e)) ? "Check the direction of the inequality (it flips when you multiply or divide by a negative)." : "Check the critical values and whether the end points are included.";
      }
    } catch (e) {}
    return "";
  };
  const M = { v: 1, diagnose, evalC, cplxOf, norm, tokenize, parse, evalAt, varsOf, fromTex, check, keysOfPoint, candidates, inText, toTex, equivTrees, numMatch, ineqSame };
  if (typeof window !== "undefined") window.ocMath = M;
  if (typeof module !== "undefined") module.exports = M;
})();
