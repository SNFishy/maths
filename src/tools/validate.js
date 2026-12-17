// node validate.js items.json : every generated answer must pass its own check, and the mark-scheme answer must be found in the typed answer.
const M = require(process.argv[3] || "../engine-new/mathcheck/view.js");
const items = JSON.parse(require("fs").readFileSync(process.argv[2], "utf8"));
let bad = 0;
for (const it of items) {
  if (it.kind === "mcq") continue;
  const r = M.check(it.a, it.chk);
  let msok = true;
  if (it.chk.t !== "ineq" && it.chk.t !== "text" && it.chk.t !== "eq") { const keys = M.keysOfPoint(it.ms[it.ms.length - 1]); msok = !keys.length || M.inText(it.a, keys); }
  if (!r.ok || !msok) { bad++; if (bad < 40) console.log(`FAIL ${it.gen} [${r.ok ? "" : "chk"}${msok ? "" : " ms"}] a=${JSON.stringify(it.a)} chk=${JSON.stringify(it.chk).slice(0, 200)} ans=${it.ans}`); }
}
console.log(`${items.length} items, ${bad} failed`);
process.exit(bad ? 1 : 0);
