# -*- coding: utf-8 -*-
"""Auto-filter candidates; one review sheet per scene showing up to 4 passing candidates (new-prompt j3+ first).
usage: python sheets.py <img_dir> <sheet_dir> <first_id> <last_id>"""
import json, os, sys, glob
from PIL import Image, ImageDraw, ImageFont
import numpy as np
img_dir, sheet_dir, a, b = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
os.makedirs(sheet_dir, exist_ok=True)
res = json.load(open("auto_check.json", encoding="utf-8")) if os.path.exists("auto_check.json") else {}
font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 26)
for sid in range(a, b + 1):
    for k in range(1, 6):
        key = f"s{sid:02d}_k{k}"
        files = sorted(glob.glob(os.path.join(img_dir, f"{key}_j*_00001_.png")))
        res.setdefault(key, {})
        for f in files:
            j = os.path.basename(f).split("_")[2]
            if j in res[key]: continue
            a_ = np.asarray(Image.open(f).convert("RGB")).astype(float); H, W = a_.shape[:2]
            border = float(np.concatenate([a_[:8].reshape(-1, 3), a_[-8:].reshape(-1, 3), a_[:, :8].reshape(-1, 3), a_[:, -8:].reshape(-1, 3)]).mean())
            if a_.mean() > 110:  # parchment engraving (etch): light page edge to edge, bottom quarter free of dark ink
                bottom = float((a_[int(H * 0.76):int(H * 0.88), 20:-20].mean(2) < 110).mean())
                ok = border > 110 and bottom < 0.03
            else:  # navy blueprint / infographic: dark edges, bottom quarter free of bright strokes
                bottom = float((a_[int(H * 0.76):int(H * 0.88), 20:-20].mean(2) > 120).mean())
                ok = border < 70 and bottom < 0.02
            res[key][j] = {"border": round(border, 1), "bottom": round(bottom, 4), "ok": ok, "file": f}
        oks = [j for j in sorted([x for x in res[key] if x.startswith("j")], key=lambda x: (-int(x[1:]) if int(x[1:]) >= 3 else 100 + int(x[1:]))) if res[key][j]["ok"]][:4]
        res[key]["_shown"] = oks
        if not oks: continue
        thumbs = []
        for j in oks:
            t = Image.open(res[key][j]["file"]).convert("RGB").resize((440, 800))
            d = ImageDraw.Draw(t); d.rectangle([0, 0, 70, 36], fill=(0, 0, 0)); d.text((8, 4), j, fill=(0, 255, 0), font=font)
            thumbs.append(t)
        sheet = Image.new("RGB", (448 * len(thumbs) - 8, 800), (255, 0, 255))
        for i, t in enumerate(thumbs): sheet.paste(t, (i * 448, 0))
        sheet.save(os.path.join(sheet_dir, f"{key}.png"))
json.dump(res, open("auto_check.json", "w", encoding="utf-8"), indent=0)
none = [k for k in res if k.startswith("s") and not res[k].get("_shown") and a <= int(k[1:3]) <= b]
print("sheets done", a, b, "no passing candidate:", none)
