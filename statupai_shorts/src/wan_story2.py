# -*- coding: utf-8 -*-
"""usage: wan_story2.py <id> <A|B> : 81-frame 16 fps clips stretched to each scene's length, blended to 24 fps,
720x1280, 30 s layout, background music only -> vids/sNN_wan2<V>_story.mp4 (scene 6 = shared A_scene6)"""
import subprocess, sys
import templates as TP, imageio_ffmpeg as I
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
sid, v = int(sys.argv[1]), sys.argv[2]; d = f"wan2/s{sid:02d}"
FR = TP.FRAMES; total = sum(FR)
inputs, fc = [], []
for k, n in enumerate(FR, start=1):
    clip = f"{d}/{v if k <= 5 else 'A'}_scene{k}.mp4"; inputs += ["-i", clip]
    nf, _ = I.count_frames_and_secs(clip)
    f = ((n + 2) / 24) / (nf / 16)                      # stretch so the clip covers the scene (+2 frames spare)
    fc.append(f"[{k - 1}:v]setpts=PTS*{f:.5f},framerate=fps=24,scale=720:1280:flags=bicubic,tpad=stop_mode=clone:stop=6,"
              f"trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[v{k}]")
    print("scene", k, "clip frames", nf, "stretch", round(f, 3))
fc.append("".join(f"[v{k}]" for k in range(1, 7)) + f"concat=n=6:v=1:a=0,trim=end_frame={total}[v]")
inputs += ["-i", f"audiofix/s{sid:02d}_music.mp3"]
fc.append(f"[6:a]volume=-12dB,atrim=end={total / 24:.4f},asetpts=PTS-STARTPTS[a]")
out = f"vids/s{sid:02d}_wan2{v}_story.mp4"
p = subprocess.run([FF, "-hide_banner", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    "-movflags", "+faststart", out], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("exit", p.returncode, p.stderr[-800:] if p.returncode else "")
print(out, I.count_frames_and_secs(out))
