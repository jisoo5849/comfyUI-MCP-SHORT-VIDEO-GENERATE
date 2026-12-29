import json, os, sys
d = os.path.abspath(".")
ids = [int(x) for x in sys.argv[1].split(",")]
p = []
for i in ids:
    for k in range(1, 6): p.append(os.path.join(d, "chosen", f"sf67_s{i:02d}_k{k}.png"))
    p.append(os.path.join(d, "vapi", f"v{i:02d}.json"))
if len(sys.argv) > 2:
    for m in range(3): p.append(os.path.join(d, "chosen", f"sf67_end{m}.png"))
miss = [x for x in p if not os.path.exists(x)]
print("MISSING", miss) if miss else print(json.dumps(p))
