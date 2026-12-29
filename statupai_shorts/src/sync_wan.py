import os, shutil, glob
R = r"D:\Sam_261006\ComfyUI-MCP-\statupai_shorts"
T = os.path.join(R, "tests", "wan_2026-12-08"); os.makedirs(os.path.join(T, "clips_16fps"), exist_ok=True)
for f in glob.glob("wan/s01/scene*.mp4"): shutil.copy2(f, os.path.join(T, "clips_16fps", os.path.basename(f)))
for a, b in (("vids/s01_wan_story.mp4", "s01_wan_story_24fps.mp4"), ("wan/01_LTX_vs_Wan.mp4", "01_비교_LTX_대_Wan_자막없음.mp4"),
             ("wan/01_wan_captions.mp4", "01_Wan시험_자막.mp4"), ("vstrips/c01_wan.png", "c01_wan_검수표.png"),
             ("vstrips/c01.png", "c01_ltx_검수표.png"), ("wan/w01.json", "w01_api.json")):
    shutil.copy2(a, os.path.join(T, b))
for f in ("build_wan.py", "wan_story.py", "wan_wait.py", "wan_cmp_video.py", "shk_cmp.py", "sync_wan.py"):
    shutil.copy2(f, os.path.join(R, "src", f))
wk = os.path.join(os.path.expanduser("~"), "Downloads", "숏폼", "_작업자료", "scripts")
for f in ("build_wan.py", "wan_story.py", "wan_wait.py"): shutil.copy2(f, os.path.join(wk, f))
print("ok")
