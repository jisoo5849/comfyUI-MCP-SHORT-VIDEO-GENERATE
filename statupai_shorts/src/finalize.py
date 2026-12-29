# usage: python finalize.py <sid> [threshold]  -> compare sheet, auto still-replacement of scenes where new strokes appear,
# captions + Elixir ending, saved to Downloads\숏폼\NN_name.mp4 ; log in final_log.json
import json, os, subprocess, sys
import lib
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
PY = r"C:/Users/shj04/miniconda3/envs/sec_env/python.exe"
OUT = os.path.join(os.path.expanduser("~"), "Downloads", "숏폼")
os.makedirs(OUT, exist_ok=True)
sid = int(sys.argv[1]); thr = float(sys.argv[2]) if len(sys.argv) > 2 else 4.0
spec = [s for s in lib.all_specs() if s[0] == sid][0]
src = f"vids/s{sid:02d}_story.mp4"
r = subprocess.run([PY, "-X", "utf8", "vcompare.py", str(sid), src, f"vstrips/c{sid:02d}.png"], capture_output=True, text=True)
sc = json.loads(r.stdout.strip().splitlines()[-1])["change"]
still = [k for k, v in sc.items() if v >= thr]
dst = os.path.join(OUT, f"{sid:02d}_{spec[1]}.mp4")
cmd = [PY, "-X", "utf8", "post.py", str(sid), src, dst] + (["--still", ",".join(still)] if still else [])
p = subprocess.run(cmd, capture_output=True, text=True)
log = json.load(open("final_log.json", encoding="utf-8")) if os.path.exists("final_log.json") else {}
log[f"{sid:02d}"] = {"change": sc, "still": still, "out": dst, "ok": p.returncode == 0 and os.path.exists(dst)}
json.dump(log, open("final_log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(sid, "still", still, "ok", log[f"{sid:02d}"]["ok"], p.stderr[-300:] if p.returncode else "")
