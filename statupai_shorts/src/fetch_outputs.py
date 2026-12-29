# usage: python fetch_outputs.py <prompt_id> <dest_dir>   -> downloads all images/videos/audio of a finished job
import json, os, sys, urllib.request, urllib.parse
pid, dest = sys.argv[1], sys.argv[2]
os.makedirs(dest, exist_ok=True)
h = json.load(urllib.request.urlopen(f"http://127.0.0.1:8188/history/{pid}", timeout=30))[pid]
n = 0
for nid, o in h["outputs"].items():
    for key in ("images", "audio", "video", "gifs"):
        for f in o.get(key, []):
            name = f["filename"]; sub = f.get("subfolder", "")
            local = os.path.join(dest, name)
            if os.path.exists(local): continue
            q = urllib.parse.urlencode({"filename": name, "subfolder": sub, "type": f.get("type", "output")})
            urllib.request.urlretrieve(f"http://127.0.0.1:8188/view?{q}", local); n += 1
print(pid, h["status"].get("status_str"), "downloaded", n)
