import json, os
j = json.load(open("final_log.json", encoding="utf-8"))
md = os.path.join(os.path.dirname(j["56"]["out"]), "_작업자료", "진행상황.md")
t = open(md, encoding="utf-8").read()
print(len(t.splitlines())); print("\n".join(l for l in t.splitlines()[:40]))
