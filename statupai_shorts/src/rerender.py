# -*- coding: utf-8 -*-
"""Re-render the finished shorts with the same story video, stills and captions.
usage: rerender.py <post_script> <out_dir> [06,07,...]   -> <out_dir>/<sid>.mp4 (ASCII names)"""
import json, os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
PY = r"C:/Users/shj04/miniconda3/envs/sec_env/python.exe"
script, out = sys.argv[1], sys.argv[2]
only = sys.argv[3].split(",") if len(sys.argv) > 3 else None
os.makedirs(out, exist_ok=True)
log = json.load(open("final_log.json", encoding="utf-8"))
for sid, e in sorted(log.items()):
    if not e.get("ok") or (only and sid not in only):
        continue
    dst = os.path.join(out, f"{sid}.mp4")
    cmd = [PY, "-X", "utf8", script, str(int(sid)), f"vids/s{sid}_story.mp4", dst]
    if e["still"]:
        cmd += ["--still", ",".join(e["still"])]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(sid, p.stdout.strip()[-120:], p.stderr[-300:] if p.returncode else "", flush=True)
