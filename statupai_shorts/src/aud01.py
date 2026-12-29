# -*- coding: utf-8 -*-
# Split the story mix into music and sound effects: story audio = music * 10^(-12/20) + LTX scene sounds.
import subprocess, numpy as np, json, sys
import templates as TP
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
SR = 48000
def dec(p):
    r = subprocess.run([FF, "-v", "error", "-i", p, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).astype(np.float64)
sid = sys.argv[1] if len(sys.argv) > 1 else "01"
mix = dec(sys.argv[2] if len(sys.argv) > 2 else f"vids/s{sid}_story.mp4"); mus = dec(f"audiofix/s{sid}_music.mp3")
g = 10 ** (-12 / 20)
a, b = mix.mean(1), mus.mean(1) * g
n = len(a); N = 1 << int(np.ceil(np.log2(2 * n)))
c = np.fft.irfft(np.fft.rfft(a, N) * np.conj(np.fft.rfft(b[:n], N)), N)
lags = np.r_[0:4800, N - 4800:N]; best = lags[np.argmax(c[lags])]; lag = best if best < N // 2 else best - N
print("mix", mix.shape, "music", mus.shape, "lag samples", lag)
ms = np.zeros_like(mix)
src = mus * g
if lag >= 0: ms[lag:] = src[:len(mix) - lag]
else: ms[:] = src[-lag:-lag + len(mix)]
sfx = mix - ms
FR = TP.frames_for(round(len(mix) / SR * 24)); bnd = np.cumsum([0] + FR) / 24
def db(x): return 20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-12)
rows = []
for i in range(6):
    s, e = int(bnd[i] * SR), int(bnd[i + 1] * SR)
    x = sfx[s:e].mean(1)
    # clicks: short sharp peaks in the high-passed envelope (10 ms frames)
    hp = np.diff(x, prepend=0); fr = 480; m = len(hp) // fr
    env = np.sqrt((hp[:m * fr].reshape(m, fr) ** 2).mean(1)); med = np.median(env) + 1e-9
    peaks = int(((env[1:-1] > 4 * med) & (env[1:-1] >= env[:-2]) & (env[1:-1] >= env[2:])).sum())
    rows.append((i + 1, round(bnd[i], 2), round(bnd[i + 1], 2), round(db(mix[s:e]), 1), round(db(ms[s:e]), 1), round(db(sfx[s:e]), 1), peaks))
print("scene start end  mix_dB music_dB sfx_dB clicks")
for r in rows: print(*r)
# first 8 s in 0.5 s steps
print("0.5 s steps (sfx dB / clicks):")
for t in np.arange(0, 8, 0.5):
    s, e = int(t * SR), int((t + 0.5) * SR); x = sfx[s:e].mean(1)
    hp = np.diff(x, prepend=0); fr = 480; m = len(hp) // fr
    env = np.sqrt((hp[:m * fr].reshape(m, fr) ** 2).mean(1)); med = np.median(env) + 1e-9
    print(f"{t:4.1f}s sfx {db(x):6.1f} music {db(ms[s:e].mean(1)):6.1f} peak/med {env.max()/med:5.1f}")
np.save(f"audiofix/s{sid}_lag.npy", np.array([lag]))
