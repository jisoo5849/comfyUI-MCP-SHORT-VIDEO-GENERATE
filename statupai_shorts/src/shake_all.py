# -*- coding: utf-8 -*-
"""Shake table for the finished shorts. usage: shake_all.py <out.json> [final|story|both] [dir_override]
Paths come from final_log.json (Korean names stay intact inside Python)."""
import json, os, sys
import shake

HERE = os.path.dirname(os.path.abspath(__file__))
log = json.load(open(os.path.join(HERE, "final_log.json"), encoding="utf-8"))
mode = sys.argv[2] if len(sys.argv) > 2 else "both"
over = sys.argv[3] if len(sys.argv) > 3 else None
res = {}
for sid, e in sorted(log.items()):
    if not e.get("ok"):
        continue
    row = {"still": [int(k) for k in e["still"]]}
    if mode in ("final", "both"):
        p = e["out"] if not over else os.path.join(over, f"{sid}.mp4")
        row["final"] = shake.measure(p)
    if mode in ("story", "both"):
        row["story"] = shake.measure(os.path.join(HERE, "vids", f"s{sid}_story.mp4"))
    res[sid] = row
    for kind in ("final", "story"):
        if kind in row:
            cells = []
            for r in row[kind]:
                mark = "*" if r["scene"] in row["still"] else " "
                cells.append(f"{r['scene']}{mark}{r['shake']:.2f}")
            print(sid, kind.ljust(5), "  ".join(cells), flush=True)
json.dump(res, open(sys.argv[1], "w", encoding="utf-8"), indent=1)
