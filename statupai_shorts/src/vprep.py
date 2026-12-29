# usage: python vprep.py [limit_s]  -> waits for every job in vjobs.json, downloads story mp4 to vids/, makes vstrips/sNN.png
import json, os, sys, time, subprocess, urllib.request, urllib.parse
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
PY = r"C:/Users/shj04/miniconda3/envs/sec_env/python.exe"
limit = float(sys.argv[1]) if len(sys.argv) > 1 else 6 * 3600
os.makedirs("vids", exist_ok=True); os.makedirs("vstrips", exist_ok=True)
t0 = time.time(); done = set()
while time.time() - t0 < limit:
    jobs = json.load(open("vjobs.json", encoding="utf-8"))
    fin = json.load(open("final_log.json", encoding="utf-8")) if os.path.exists("final_log.json") else {}
    todo = [s for s in jobs if s not in done and s not in fin]
    if not todo: break
    for s in todo:
        pid = jobs[s]
        try: h = json.load(urllib.request.urlopen(f"http://127.0.0.1:8188/history/{pid}", timeout=20))
        except Exception: continue
        if pid not in h: continue
        if os.path.exists(f"vids/s{s}_story.mp4"):
            r = subprocess.run([sys.executable, "-X", "utf8", "finalize.py", str(int(s))], capture_output=True, text=True)
            print(s, "final", r.stdout.strip()[-200:], flush=True); done.add(s); continue
        st = h[pid]["status"].get("status_str")
        if st != "success":
            print(s, pid[:8], "STATUS", st, flush=True); done.add(s); continue
        got = None
        for o in h[pid]["outputs"].values():
            for key in ("images", "video", "gifs"):
                for f in o.get(key, []):
                    if f["filename"].startswith("story") and f["filename"].endswith(".mp4"): got = f
        if not got: print(s, "no story mp4", flush=True); done.add(s); continue
        q = urllib.parse.urlencode({"filename": got["filename"], "subfolder": got.get("subfolder", ""), "type": got.get("type", "output")})
        urllib.request.urlretrieve(f"http://127.0.0.1:8188/view?{q}", f"vids/s{s}_story.mp4")
        r = subprocess.run([sys.executable, "-X", "utf8", "finalize.py", str(int(s))], capture_output=True, text=True)
        print(s, "final", r.stdout.strip()[-200:], r.stderr.strip()[-200:], round(time.time() - t0), flush=True); done.add(s)
    time.sleep(20)
print("vprep end", sorted(done))
