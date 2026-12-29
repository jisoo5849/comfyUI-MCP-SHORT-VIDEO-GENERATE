# -*- coding: utf-8 -*-
# Side-by-side LTX | Wan (no captions, music of the Wan story) + Wan version with captions, into Downloads\숏폼\_시험
import os, subprocess, sys, json, shutil
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
FONT = "C\:/Windows/Fonts/malgunbd.ttf"
out_dir = os.path.join(os.path.expanduser("~"), "Downloads", "숏폼", "_시험"); os.makedirs(out_dir, exist_ok=True)
lab = lambda t: f"drawtext=fontfile='{FONT}':text='{t}':fontsize=40:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=12:x=(w-text_w)/2:y=24"
cmp = "wan/01_LTX_vs_Wan.mp4"
p = subprocess.run([FF, "-hide_banner", "-y", "-i", "vids/s01_story_orig.mp4", "-i", "vids/s01_wan_story.mp4", "-filter_complex",
    f"[0:v]{lab('LTX-2.5')}[a];[1:v]{lab('Wan 2.2 14B')}[b];[a][b]hstack=inputs=2[v]", "-map", "[v]", "-map", "1:a",
    "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-c:a", "copy", "-movflags", "+faststart", cmp], capture_output=True, text=True)
print("cmp", p.returncode, p.stderr[-400:] if p.returncode else "")
p = subprocess.run([sys.executable, "-X", "utf8", "post.py", "1", "vids/s01_wan_story.mp4", "wan/01_wan_captions.mp4"], capture_output=True, text=True)
print(p.stdout.strip(), p.stderr[-400:])
for a, b in ((cmp, "01_비교_LTX_대_Wan_자막없음.mp4"), ("wan/01_wan_captions.mp4", "01_Wan시험_자막.mp4")):
    shutil.copy2(a, os.path.join(out_dir, b)); print(os.path.join(out_dir, b))
