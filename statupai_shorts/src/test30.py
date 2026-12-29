# -*- coding: utf-8 -*-
# Offline check of the 30 s design (no server): 1) job file for a new short, 2) old 25 s re-render unchanged,
# 3) a 30 s render from the approved stills of short 56 with a stand-in story (black video + its own sound, padded).
import json, subprocess, sys, hashlib
import templates as TP, imageio_ffmpeg as I
PY = sys.executable
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
print("FRAMES", TP.FRAMES, sum(TP.FRAMES), round(sum(TP.FRAMES) / 24, 3), "s; 8n+1:", all((f - 1) % 8 == 0 for f in TP.FRAMES))
r = subprocess.run([PY, "-X", "utf8", "build_sf.py", "52", "test30/v52.json"], capture_output=True, text=True); print("build_sf 52:", r.stdout.strip())
wf = json.load(open("test30/v52.json", encoding="utf-8"))
print("job frames:", [wf[f"{k}053"]["inputs"]["value"] for k in range(1, 7)])
# 2) old layout re-render must match the delivered 56 exactly
r = subprocess.run([PY, "-X", "utf8", "post.py", "56", "vids/s56_story.mp4", "test30/56_old.mp4", "--still", "1,3,4,5"], capture_output=True, text=True); print(r.stdout.strip())
def vhash(p):
    out = subprocess.run([FF, "-v", "error", "-i", p, "-map", "0:v", "-f", "md5", "-"], capture_output=True, text=True).stdout.strip()
    return out
print("old re-render same as delivered after/56:", vhash("test30/56_old.mp4") == vhash("after/56.mp4"))
# 3) 30 s stand-in
n = sum(TP.FRAMES)
subprocess.run([FF, "-v", "error", "-y", "-f", "lavfi", "-i", f"color=c=black:s=720x1280:r=24", "-i", "vids/s56_story.mp4",
                "-map", "0:v", "-map", "1:a", "-af", f"apad=whole_dur={n / 24:.4f}", "-frames:v", str(n), "-t", f"{n / 24:.4f}",
                "-c:v", "libx264", "-preset", "ultrafast", "-c:a", "aac", "test30/s56_fake30.mp4"], check=True)
print("stand-in frames:", I.count_frames_and_secs("test30/s56_fake30.mp4"))
r = subprocess.run([PY, "-X", "utf8", "post.py", "56", "test30/s56_fake30.mp4", "test30/56_30s.mp4", "--still", "1,2,3,4,5,6"], capture_output=True, text=True); print(r.stdout.strip(), r.stderr[-400:])
print("30 s result frames:", I.count_frames_and_secs("test30/56_30s.mp4"))
import shake
print("shake:", [(s["scene"], s["shake"]) for s in shake.measure("test30/56_30s.mp4")], "layout", shake.FR)
b = [0]
for f in TP.FRAMES: b.append(b[-1] + f)
fr = [70, b[1] + 60, b[2] + 60, b[3] + 60, b[4] + 70, b[5] - 2, b[5] + 3, b[5] + 6, b[5] + 12, n - 1]
sel = "+".join(f"eq(n\,{f})" for f in fr)
subprocess.run([FF, "-y", "-v", "error", "-i", "test30/56_30s.mp4", "-vf", f"select='{sel}',scale=288:512,tile=5x2", "-frames:v", "1", "-fps_mode", "vfr", "test30/fs_56_30s.png"], check=True)
print("sheet frames", fr, "end card starts at", b[5], round(b[5] / 24, 3), "s")
