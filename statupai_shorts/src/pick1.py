import os, json, lib
picks = json.load(open("picks.json", encoding="utf-8"))
log = json.load(open("final_log.json", encoding="utf-8"))
for s in lib.all_specs():
    sid = s[0]
    if sid > 51: continue
    have = [k for k in range(1, 6) if os.path.exists(f"chosen/sf67_s{sid:02d}_k{k}.png")]
    done = f"{sid:02d}" in log
    if len(have) == 5 and not done:
        print(sid, s[1], "music", s[2], [c for c in s[4]][0])
