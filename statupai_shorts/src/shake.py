# -*- coding: utf-8 -*-
"""Measure camera shake per scene.
usage: shake.py <video.mp4> [--json out.json]
Frame-to-frame translation by phase correlation on the area above the captions (top 944 px).
shake = RMS distance (px) of the camera path from its 9-frame moving average: smooth motion -> ~0.
jumps = share of frames that move 0.4 px or more."""
import json, subprocess, sys
import numpy as np
import templates as TP

FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
W, H = 720, 944
FR = TP.FRAMES_25            # layout of the last measured video (set per file in measure)
BOUNDS = np.cumsum([0] + FR)


def frames(path):
    p = subprocess.Popen([FF, "-v", "error", "-i", path, "-vf", f"crop={W}:{H}:0:0,format=gray",
                          "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
    n = W * H
    while True:
        b = p.stdout.read(n)
        if len(b) < n:
            break
        yield np.frombuffer(b, np.uint8).reshape(H, W).astype(np.float32)
    p.wait()


WIN = np.outer(np.hanning(H), np.hanning(W)).astype(np.float32)


def spec(a):
    return np.fft.rfft2((a - a.mean()) * WIN)


def peak(c, m, p):
    d = m - 2 * c + p
    return 0.0 if abs(d) < 1e-12 else 0.5 * (m - p) / d


def shift(Fa, Fb):
    R = Fb * np.conj(Fa)
    R /= np.abs(R) + 1e-6
    r = np.fft.irfft2(R, s=(H, W))
    iy, ix = np.unravel_index(np.argmax(r), r.shape)
    dy = iy + peak(r[iy, ix], r[iy - 1, ix], r[(iy + 1) % H, ix])
    dx = ix + peak(r[iy, ix], r[iy, ix - 1], r[iy, (ix + 1) % W])
    if dy > H / 2: dy -= H
    if dx > W / 2: dx -= W
    return dx, dy


def smooth(v, k=9):
    pad = np.pad(v, (k // 2, k // 2), mode="reflect")
    return np.convolve(pad, np.ones(k) / k, mode="valid")


def measure(path):
    d, prev = [], None
    for fr in frames(path):
        F = spec(fr)
        d.append((0.0, 0.0) if prev is None else shift(prev, F))
        prev = F
    d = np.array(d)
    global FR, BOUNDS
    FR = TP.frames_for(len(d))  # 25 s or 30 s layout from the frame count
    BOUNDS = np.cumsum([0] + FR)
    out = []
    for i in range(len(FR)):
        a, b = BOUNDS[i] + 1, min(BOUNDS[i + 1], len(d))  # skip the cut into this scene
        seg = d[a:b]
        if len(seg) < 10:
            out.append(None); continue
        path_ = np.cumsum(seg, axis=0)
        res = np.stack([path_[:, j] - smooth(path_[:, j]) for j in (0, 1)], axis=1)
        out.append({"scene": i + 1,
                     "shake": round(float(np.sqrt((res ** 2).sum(1).mean())), 3),
                     "jumps": round(float((np.hypot(seg[:, 0], seg[:, 1]) >= 0.4).mean()), 3),
                     "move": round(float(np.hypot(*path_[-1])), 2)})
    return out


if __name__ == "__main__":
    res = measure(sys.argv[1])
    for r in res:
        if r: print(f"  scene {r['scene']}: shake {r['shake']:.3f}px  jumps {r['jumps']:.2f}  move {r['move']:.1f}px")
    if "--json" in sys.argv:
        json.dump(res, open(sys.argv[sys.argv.index("--json") + 1], "w"), indent=1)
