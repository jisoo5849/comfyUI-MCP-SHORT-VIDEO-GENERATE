import os, urllib.request, urllib.parse, hashlib
names = [f"sf67_s01_k{k}.png" for k in range(1, 6)] + ["sf67_end1.png"]
for n in names:
    q = urllib.parse.urlencode({"filename": n, "type": "input", "subfolder": ""})
    try:
        b = urllib.request.urlopen(f"http://127.0.0.1:8188/view?{q}", timeout=30).read()
        loc = open(os.path.join("chosen", n), "rb").read()
        print(n, "server", len(b), "local", len(loc), "same", hashlib.md5(b).hexdigest() == hashlib.md5(loc).hexdigest())
    except Exception as e:
        print(n, "ERR", e)
