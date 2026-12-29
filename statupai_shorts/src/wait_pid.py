import json, sys, time, urllib.request
pid = sys.argv[1]; limit = float(sys.argv[2]) if len(sys.argv) > 2 else 3000
t0 = time.time()
while time.time() - t0 < limit:
    try:
        h = json.load(urllib.request.urlopen(f"http://127.0.0.1:8188/history/{pid}", timeout=20))
        if pid in h and h[pid].get("status", {}).get("completed") is not None or (pid in h and h[pid]["status"].get("status_str") in ("success", "error")):
            print(pid, h[pid]["status"].get("status_str"), round(time.time() - t0)); break
    except Exception as e:
        pass
    time.sleep(10)
else:
    print("timeout")
