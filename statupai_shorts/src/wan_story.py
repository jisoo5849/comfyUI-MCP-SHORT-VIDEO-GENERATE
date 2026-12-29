# -*- coding: utf-8 -*-
"""usage: wan_story.py <id> : wan/sNN/scene1..6.mp4 (16 fps) -> 24 fps by frame blending, 720x1280, trimmed to the
30 s layout, joined, with the short's own background music only (-12 dB) -> vids/sNN_wan_story.mp4"""
import subprocess, sys
import templates as TP, imageio_ffmpeg as I
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
sid = int(sys.argv[1]); d = f"wan/s{sid:02d}"
FR = TP.FRAMES; total = sum(FR)
inputs, fc = [], []
for k, n in enumerate(FR, start=1):
    inputs += ["-i", f"{d}/scene{k}.mp4"]
    fc.append(f"[{k - 1}:v]framerate=fps=24,scale=720:1280:flags=bicubic,tpad=stop_mode=clone:stop=6,"
              f"trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{k}]")
fc.append("".join(f"[v{k}]" for k in range(1, 7)) + f"concat=n=6:v=1:a=0,trim=end_frame={total}[v]")
inputs += ["-i", f"audiofix/s{sid:02d}_music.mp3"]
fc.append(f"[6:a]volume=-12dB,atrim=end={total / 24:.4f},asetpts=PTS-STARTPTS[a]")
out = f"vids/s{sid:02d}_wan_story.mp4"
p = subprocess.run([FF, "-hide_banner", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("exit", p.returncode, p.stderr[-800:] if p.returncode else "")
for k in range(1, 7): print("scene", k, I.count_frames_and_secs(f"{d}/scene{k}.mp4"))
print(out, I.count_frames_and_secs(out))
