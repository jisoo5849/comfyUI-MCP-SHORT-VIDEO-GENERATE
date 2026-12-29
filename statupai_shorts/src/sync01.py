import json, os, shutil
R = r"D:\Sam_261006\ComfyUI-MCP-\statupai_shorts"
out = json.load(open("final_log.json", encoding="utf-8"))["01"]["out"]
pairs = [(out, os.path.join(R, "final", os.path.basename(out))),
         ("vids/s01_story.mp4", os.path.join(R, "story_raw", "s01_story.mp4")),
         ("vids/s01_story_orig.mp4", os.path.join(R, "story_raw", "s01_story_orig.mp4")),
         ("audiofix/s01_music.mp3", os.path.join(R, "story_raw", "s01_music.mp3")),
         ("final_log.json", os.path.join(R, "data", "final_log.json"))]
for f in ("fixaud.py", "aud01.py", "vcmp01.py"): pairs.append((f, os.path.join(R, "src", f)))
for a, b in pairs: shutil.copy2(a, b); print(os.path.basename(b))
wk = os.path.join(os.path.dirname(out), "_작업자료", "scripts")
for f in ("fixaud.py", "aud01.py", "final_log.json"): shutil.copy2(f, os.path.join(wk, f))
