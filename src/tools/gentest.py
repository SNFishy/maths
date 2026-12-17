"""python3 tools/gentest.py [chapters] : make 12 of each generator and check them in node."""
import sys, os, json, subprocess, collections, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "lib"))
import mgen
chs = [int(c) for c in sys.argv[1].split(",")] if len(sys.argv) > 1 else sorted(mgen.GENS)
items, per, t0 = [], collections.Counter(), time.time()
for ch in chs:
    for f, topic, w in mgen.GENS[ch]:
        for i in range(12):
            try:
                it = mgen.make_from(f, f"test{i}")
            except Exception as e:
                print("ERROR", f.__name__, repr(e)[:300]); break
            items.append(it); per[ch] += 1
print({c: per[c] for c in chs}, f"{time.time()-t0:.1f}s")
json.dump(items, open("/tmp/gen_items.json", "w"))
subprocess.run(["node", os.path.join(os.path.dirname(os.path.abspath(__file__)), "validate.js"), "/tmp/gen_items.json", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "engine-new", "mathcheck", "view.js")])
