# -*- coding: utf-8 -*-
"""usage: python build_sf.py <id> <out_api.json> [end_idx]  (scene images must be uploaded as sf67_sNN_kK.png, endings as sf67_endM.png)"""
import json, os, subprocess, sys
import lib, templates as TP
sid, out = int(sys.argv[1]), sys.argv[2]
endm = int(sys.argv[3]) if len(sys.argv) > 3 else sid % 3
spec = [s for s in lib.all_specs() if s[0] == sid][0]
prompts = lib.scene_prompts(spec)
row_keys = set(json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "qsvm_row_keys.json"), encoding="utf-8")))
def fix_motion(k, mov):
    # images drawn before the qsvm layout change have the panels stacked: keep the old wording for them
    if spec[3][k - 1][0] == "qsvm" and f"s{sid:02d}_k{k}" not in row_keys:
        mov = mov.replace("light flows along the thick arrow", "light flows down the thick arrow").replace("to the right panel, the dots in the right panel", "to the lower panel, the dots in the lower panel")
    return mov
prompts = [(img, fix_motion(k, mov)) for k, (img, mov) in enumerate(prompts, start=1)]
scenes = []
for k, (img, mov) in enumerate(prompts, start=1):
    scenes.append({"frames": TP.FRAMES[k - 1], "video": mov, "image": img, "image_file": f"sf67_s{sid:02d}_k{k}.png", "seed_offset": sid * 10 + k})
scenes.append({"frames": TP.FRAMES[5], "video": TP.END_VIDEO, "image": "", "image_file": f"sf67_end{endm}.png", "seed_offset": sid * 10 + 6})
scn = {"prefix": f"sf67v/s{sid:02d}", "music": TP.MUSIC[spec[2]] + ", short-form background music", "scenes": scenes}
tmp = os.path.join(os.path.dirname(os.path.abspath(out)), f"scenes_s{sid:02d}.json")
json.dump(scn, open(tmp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
here = os.path.dirname(os.path.abspath(__file__))
r = subprocess.run([sys.executable, "-X", "utf8", os.path.join(here, "build_storyboard.py"), tmp, out], capture_output=True, text=True)
print(r.stdout.strip(), r.stderr.strip()[-500:])
