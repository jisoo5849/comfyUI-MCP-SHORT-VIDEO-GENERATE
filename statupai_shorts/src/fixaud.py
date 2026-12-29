# -*- coding: utf-8 -*-
"""usage: fixaud.py <sid> <until_s> : remove the LTX scene sounds before <until_s> s (keep only the background music there),
50 ms crossfade back to the original mix. Original story kept as vids/sNN_story_orig.mp4."""
import os, shutil, subprocess, sys, numpy as np
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
SR = 48000
sid, until = sys.argv[1], float(sys.argv[2])
def dec(p):
    r = subprocess.run([FF, "-v", "error", "-i", p, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(np.float64)
story, orig = f"vids/s{sid}_story.mp4", f"vids/s{sid}_story_orig.mp4"
if not os.path.exists(orig): shutil.copy2(story, orig)
mix = dec(orig); mus = dec(f"audiofix/s{sid}_music.mp3")[:len(mix)] * 10 ** (-12 / 20)   # lag measured 0
w = np.ones(len(mix)); a = int(until * SR); f = int(0.05 * SR)
w[:a] = 0.0; w[a:a + f] = np.linspace(0, 1, f)                    # weight of the scene sounds
new = mus + (mix - mus) * w[:, None]
tmp = f"audiofix/s{sid}_new.f32"; new.astype(np.float32).tofile(tmp)
subprocess.run([FF, "-v", "error", "-y", "-i", orig, "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", tmp,
                "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", story], check=True)
print("written", story, "peak", round(float(np.abs(new).max()), 3))
