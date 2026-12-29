# Compare before/after renders frame by frame (full frame incl. captions): mean abs difference per scene (0-255 levels)
import json, subprocess, numpy as np
import templates as TP
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
W, H = 360, 640
def frames(p):
    r = subprocess.run([FF, "-v", "error", "-i", p, "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.uint8).reshape(-1, H, W).astype(np.int16)
log = json.load(open("final_log.json", encoding="utf-8"))
for sid in sorted(log):
    a, b = frames(f"before/{sid}.mp4"), frames(f"after/{sid}.mp4")
    B = np.cumsum([0] + TP.frames_for(len(a)))  # 25 s or 30 s layout
    st = [int(k) for k in log[sid]["still"]]
    cap = []
    for i in range(6):
        d = np.abs(a[B[i]:B[i+1]] - b[B[i]:B[i+1]])
        cap.append(f"{i+1}{'*' if i+1 in st else ' '}{d.mean():.2f}/{d[:, int(H*0.75):int(H*0.87)].mean():.2f}")
    print(sid, len(a), len(b), "  ".join(cap), flush=True)
