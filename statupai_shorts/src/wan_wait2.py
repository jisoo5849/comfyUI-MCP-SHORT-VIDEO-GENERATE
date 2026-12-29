# -*- coding: utf-8 -*-
"""usage: wan_wait2.py <prompt_id> <id> : wait, download all clips (named by their prefix), server time, build A and B stories"""
import json, os, re, subprocess, sys, time, urllib.request, urllib.parse
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
pid, sid = sys.argv[1], int(sys.argv[2]); d = f"wan2/s{sid:02d}"; os.makedirs(d, exist_ok=True)
t0 = time.time(); h = {}
while time.time() - t0 < 3 * 3600:
    try: h = json.load(urllib.request.urlopen(f"http://127.0.0.1:8188/history/{pid}", timeout=20))
    except Exception: h = {}
    if pid in h: break
    time.sleep(20)
e = h[pid]; st = e["status"]; ts = {m[0]: m[1].get("timestamp") for m in st.get("messages", [])}
print("status", st.get("status_str"), "server seconds", round((ts.get("execution_success", ts.get("execution_error", 0)) - ts.get("execution_start", 0)) / 1000, 1), flush=True)
if st.get("status_str") != "success":
    print(json.dumps(st.get("messages", [])[-1], ensure_ascii=False)[:1500]); sys.exit(1)
for o in e["outputs"].values():
    for key in ("images", "video", "gifs"):
        for f in o.get(key, []):
            if not f["filename"].endswith(".mp4"): continue
            name = re.sub(r"_\d+_\.mp4$", "", f["filename"])
            q = urllib.parse.urlencode({"filename": f["filename"], "subfolder": f.get("subfolder", ""), "type": f.get("type", "output")})
            urllib.request.urlretrieve(f"http://127.0.0.1:8188/view?{q}", f"{d}/{name}.mp4"); print("got", name, flush=True)
for v in ("A", "B"):
    r = subprocess.run([sys.executable, "-X", "utf8", "wan_story2.py", str(sid), v], capture_output=True, text=True, encoding="utf-8", errors="replace")
    print(r.stdout[-1200:], r.stderr[-600:], flush=True)
