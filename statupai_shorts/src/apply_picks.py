# usage: python apply_picks.py review_a.json [review_b.json ...]  -> copies chosen images to chosen/, prints scenes needing redraw
import json, shutil, sys, os, glob
auto = json.load(open("auto_check.json", encoding="utf-8"))
picks = json.load(open("picks.json", encoding="utf-8")) if os.path.exists("picks.json") else {}
redo = []
for fn in sys.argv[1:]:
    for key, r in json.load(open(fn, encoding="utf-8")).items():
        j = r.get("pick")
        if not j:
            redo.append(key); continue
        src = auto[key][j]["file"]
        dst = os.path.join("chosen", f"sf67_{key}.png")
        shutil.copyfile(src, dst); picks[key] = j
json.dump(picks, open("picks.json", "w", encoding="utf-8"), indent=0)
print("picked", len(picks), "redo", redo)
