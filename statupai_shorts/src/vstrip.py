# usage: python vstrip.py <story.mp4> <out.png> : last-moment frame of scenes 1-5 side by side (label k under each)
import subprocess, sys, os
import templates as TP
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
src, out = sys.argv[1], sys.argv[2]
b = [0]
for f in TP.frames_of(src): b.append(b[-1] + f)
sel = "+".join(f"eq(n\,{b[k] - 3})" for k in range(1, 6))
cmd = [FF, "-hide_banner", "-loglevel", "error", "-y", "-i", src, "-vf",
       f"select='{sel}',scale=360:-1,tile=5x1:padding=6:color=magenta", "-frames:v", "1", "-vsync", "vfr", out]
r = subprocess.run(cmd, capture_output=True, text=True)
print(out, r.returncode, r.stderr[-300:])
