# usage: python vcompare.py <sid> <story.mp4> <out.png>  (sec_env python)
# row 1: approved still per scene, row 2: middle frame, row 3: frame near scene end. prints change score per scene.
import subprocess, sys, os, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont
import templates as TP
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
sid, src, out = int(sys.argv[1]), sys.argv[2], sys.argv[3]
b = [0]
for f in TP.frames_of(src): b.append(b[-1] + f)
def frame(n):
    r = subprocess.run([FF, "-hide_banner", "-loglevel", "error", "-i", src, "-vf", f"select=eq(n\,{n})", "-frames:v", "1",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
    return r.stdout
probe = subprocess.run([FF, "-hide_banner", "-i", src], capture_output=True, text=True).stderr
import re
W, H = map(int, re.search(r"(\d{3,4})x(\d{3,4})", probe.split("Video:")[1]).groups())
font = ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", 22)
tw, th = 300, int(300 * H / W)
sheet = Image.new("RGB", (5 * (tw + 6), 3 * (th + 6)), (255, 0, 255))
scores = {}
for k in range(1, 6):
    still = Image.open(os.path.join("chosen", f"sf67_s{sid:02d}_k{k}.png")).convert("RGB").resize((W, H))
    mid = Image.frombytes("RGB", (W, H), frame((b[k - 1] + b[k]) // 2))
    end = Image.frombytes("RGB", (W, H), frame(b[k] - 3))
    a0 = np.asarray(still.convert("L"), float); a2 = np.asarray(end.convert("L"), float)
    # share of pixels whose brightness changed a lot (new/removed strokes), upper 3/4 only
    # new strokes: bright pixels in the video frame (mid or end) far from any bright stroke of the still
    from PIL import ImageFilter
    # light parchment (etch): ink is dark, so work on the inverted picture
    inv = a0.mean() > 110
    sl = still.convert("L").point(lambda v: 255 - v) if inv else still.convert("L")
    near = np.asarray(sl.point(lambda v: 255 if v > 90 else 0).filter(ImageFilter.MaxFilter(31)), float) > 0
    sc = []
    for im in (mid, end):
        a = np.asarray(im.convert("L"), float)
        if inv: a = 255 - a
        sc.append(float(((a > 120) & ~near).mean() * 1000))
    scores[k] = round(max(sc), 2)
    for r, im in enumerate([still, mid, end]):
        t = im.resize((tw, th)); d = ImageDraw.Draw(t)
        d.rectangle([0, 0, 120, 28], fill=(0, 0, 0)); d.text((6, 2), f"k{k} {['STILL','MID','END'][r]}", fill=(0, 255, 0), font=font)
        sheet.paste(t, ((k - 1) * (tw + 6), r * (th + 6)))
sheet.save(out)
print(json.dumps({"sid": sid, "change": scores}))
