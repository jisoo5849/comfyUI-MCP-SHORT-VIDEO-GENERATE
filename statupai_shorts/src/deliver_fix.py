# Put the shake-fixed renders into Downloads\숏폼 under their original names (never overwrite: an existing file is moved aside first)
import json, os, shutil, datetime
here = os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
log = json.load(open("final_log.json", encoding="utf-8"))
keep = os.path.join(os.path.expanduser("~"), "Downloads", "숏폼", "_작업자료", "흔들림_수정_전")
for sid, e in sorted(log.items()):
    if not e.get("ok"): continue
    src, dst = os.path.join("after", f"{sid}.mp4"), e["out"]
    if os.path.exists(dst):
        os.makedirs(keep, exist_ok=True)
        shutil.move(dst, os.path.join(keep, os.path.basename(dst)))
        print("moved existing aside:", os.path.basename(dst))
    shutil.copy2(src, dst)
    e["shake_fix"] = "2026-12-08 smooth push-in (perspective)"
    print(sid, os.path.basename(dst), os.path.getsize(dst))
json.dump(log, open("final_log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
d = os.path.dirname(e["out"])
print(sorted(os.listdir(d)))
