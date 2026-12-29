# -*- coding: utf-8 -*-
"""usage: python manifest.py <first> <last> <out.json> : expected on-image text per scene + auto-check result"""
import inspect, json, os, sys
import lib, templates as TP
a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
auto = json.load(open("auto_check.json", encoding="utf-8")) if os.path.exists("auto_check.json") else {}
FIXED = {"circuit_bars": ["q0", "q1", "q2", "q3", "H"], "heatmap": ["q0", "q1", "q2", "q3", "H"], "qnn_curve": ["LOOP"], "bloch": ["0", "1"]}
DESC = {"flow": "vertical flowchart of boxes with arrows", "hybrid": "two boxes in a loop, arrows down into a third box",
        "circuit_bars": "4-wire quantum circuit + bar chart of 8 equal bars", "qsvm": "two stacked plot panels with dots, arrow between",
        "qnn_curve": "two boxes in a loop + a falling curve chart", "table": "an icon above a 2x2 table (second row green)",
        "funnel": "rows of small icons, funnel, one icon + green check below", "heatmap": "4-wire circuit + 3x2 grid of empty cells",
        "clocks": "two stopwatches with labels, green check under the right one", "checklist": "vertical checklist rows with green checks",
        "secure": "dashed rectangle boundary with server/database/padlock inside, crossed-out cloud outside",
        "hub": "server in center, six monitors around it", "pipelines": "boxes stacked vertically with a line on the left",
        "ui_click": "software window: upload icon, big button with cursor, small bar chart", "dashboard": "2x2 dashboard tiles",
        "encode": "small empty table, arrow, three spheres with arrows", "entangle": "two spheres joined by a wavy line",
        "layers": "stacked isometric plates with labels", "report": "document page with chart, pen icon, label under it",
        "gauge": "semicircle gauge with needle, label under it", "scatter_clean": "two scatter panels BEFORE/AFTER style with arrow",
        "bloch": "one big sphere with 0 at top and 1 at bottom", "network": "network of circles with three green circles and a label", "motif": "one large line drawing (see drawing param), only the title as text", "etch": "ONE sepia antique engraving on parchment, NO text, letters or numbers at all", "bp": "ONE navy blueprint line drawing, NO text, letters or numbers at all"}
man = {}
for spec in lib.all_specs():
    sid = spec[0]
    if not (a <= sid <= b): continue
    for k, (t, title, p) in enumerate(spec[3], start=1):
        fn = TP.T[t]
        params = {n: v.default for n, v in inspect.signature(fn).parameters.items() if v.default is not inspect._empty}
        params.update(p)
        words = [title]
        for n, v in params.items():
            if n in ("top_icon", "item", "out") and t == "funnel": continue
            if n in ("top_icon", "drawing", "motion", "ko"): continue
            if isinstance(v, (list, tuple)):
                for x in v: words += (x if isinstance(x, (list, tuple)) else [x])
            elif isinstance(v, str): words.append(v)
        words += FIXED.get(t, [])
        key = f"s{sid:02d}_k{k}"
        words = [w for w in words if w]
        layout = DESC[t] + (" - " + p["drawing"] if "drawing" in p else "")
        man[key] = {"layout": layout, "expected_text": words, "auto": auto.get(key, {})}
json.dump(man, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(man))
