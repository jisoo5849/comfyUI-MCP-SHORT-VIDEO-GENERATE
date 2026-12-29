# usage: vwait.py 62,63 [limit_s] -> like vprep.py but only for the given shorts, exits when all are finalized
import json, os, sys, time, subprocess, urllib.request, urllib.parse
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
want = [f"{int(x):02d}" for x in sys.argv[1].split(",")]
limit = float(sys.argv[2]) if len(sys.argv) > 2 else 3 * 3600
jobs = json.load(open("vjobs.json", encoding="utf-8"))
t0 = time.time(); done = set()
while time.time() - t0 < limit and len(done) < len(want):
    for s in want:
        if s in done: continue
        pid = jobs[s]
        try: h = json.load(urllib.request.urlopen(f"http://127.0.0.1:8188/history/{pid}", timeout=20))
        except Exception: continue
        if pid not in h: continue
        st = h[pid]["status"].get("status_str")
        if st != "success":
            print(s, "STATUS", st, flush=True); done.add(s); continue
        got = None
        for o in h[pid]["outputs"].values():
            for key in ("images", "video", "gifs"):
                for f in o.get(key, []):
                    if f["filename"].startswith("story") and f["filename"].endswith(".mp4"): got = f
        if not got: print(s, "no story mp4", flush=True); done.add(s); continue
        q = urllib.parse.urlencode({"filename": got["filename"], "subfolder": got.get("subfolder", ""), "type": got.get("type", "output")})
        urllib.request.urlretrieve(f"http://127.0.0.1:8188/view?{q}", f"vids/s{s}_story.mp4")
        r = subprocess.run([sys.executable, "-X", "utf8", "finalize.py", str(int(s))], capture_output=True, text=True, encoding="utf-8", errors="replace")
        print(s, "final", r.stdout.strip()[-300:], r.stderr.strip()[-300:], round(time.time() - t0), flush=True); done.add(s)
    time.sleep(20)
print("vwait end", sorted(done), round(time.time() - t0))
