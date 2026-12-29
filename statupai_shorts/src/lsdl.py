import os, json
d = os.path.join(os.path.expanduser("~"), "Downloads")
for n in os.listdir(d):
    if "숏" in n or "폼" in n:
        print(repr(n), [hex(ord(c)) for c in n])
        sub = os.path.join(d, n)
        for m in sorted(os.listdir(sub)):
            p = os.path.join(sub, m)
            print("  ", repr(m), os.path.getsize(p) if os.path.isfile(p) else "dir")
log = json.load(open("final_log.json", encoding="utf-8"))
p = log["06"]["out"]
print(repr(p), os.path.exists(p))
