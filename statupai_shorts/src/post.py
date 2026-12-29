# -*- coding: utf-8 -*-
"""Finish one short: optional still-replacement of broken scenes, captions, ending Elixir card.
usage: python post.py <id> <story.mp4> <out.mp4> [--still k,k] [--img_dir DIR] [--end M]
--still k: replace scene k's picture with its approved still image (slow, sub-pixel smooth push-in), keep the sound.
           k=6 is the Elixir card: its still is sf67_endM.png (M defaults to id % 3, as in build_sf.py).
Shot timing comes from the story video's frame count (25 s or 30 s layout, templates.frames_for)."""
import os, subprocess, sys
import lib, templates as TP
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
FONT_B = "C\:/Windows/Fonts/malgunbd.ttf"
FONT_R = "C\:/Windows/Fonts/malgun.ttf"
sid, src, dst = int(sys.argv[1]), sys.argv[2], sys.argv[3]
args = sys.argv[4:]
still = [int(x) for x in args[args.index("--still") + 1].split(",")] if "--still" in args else []
img_dir = args[args.index("--img_dir") + 1] if "--img_dir" in args else "chosen"
end_m = int(args[args.index("--end") + 1]) if "--end" in args else sid % 3
spec = [s for s in lib.all_specs() if s[0] == sid][0]
caps = spec[4]
FR = TP.frames_of(src)
bounds = [0]
for f in FR: bounds.append(bounds[-1] + f)
fps = 24.0
work = os.path.join(os.path.dirname(os.path.abspath(__file__)), "captions_tmp", f"s{sid:02d}")
os.makedirs(work, exist_ok=True)

def tfile(name, text):
    p = os.path.join(work, name)
    open(p, "w", encoding="utf-8").write(text)
    return p.replace("\\", "/").replace(":", "\:")

FADE = 0.3
def alpha(s, e):
    return (f"if(lt(t,{s}),0,if(lt(t,{s + FADE}),(t-{s})/{FADE},if(lt(t,{e - FADE}),1,if(lt(t,{e}),({e}-t)/{FADE},0))))")

f = []
for i, (l1, l2) in enumerate(caps):
    s = round(bounds[i] / fps + (0.3 if i == 0 else 0.12), 2)
    e = round(bounds[i + 1] / fps - 0.17, 2)
    en = f"between(t,{s},{e})"
    f.append(f"drawbox=x=0:y=ih*0.75:w=iw:h=ih*0.115:color=black@0.45:t=fill:enable='{en}'")
    for j, line in enumerate((l1, l2)):
        f.append(f"drawtext=fontfile='{FONT_B}':textfile='{tfile(f'c{i}_{j}.txt', line)}':fontsize=34:fontcolor=white:"
                 f"alpha='{alpha(s, e)}':borderw=2:bordercolor=black@0.6:x=(w-text_w)/2:y=h*0.768+{j}*52:enable='{en}'")
# Elixir card text. 25 s layout: 3 s card, text fades in over 0.6 s from 0.18 s in (kept for re-renders).
# 30 s layout: 1 s card, text comes in with the cut and is fully shown after 0.2 s.
END_IN, END_FADE = (0.18, 0.6) if FR == TP.FRAMES_25 else (0.0, 0.2)
END_T = round(bounds[5] / fps + END_IN, 2)
ea = f"if(lt(t,{END_T}),0,if(lt(t,{END_T + END_FADE}),(t-{END_T})/{END_FADE},1))"
f.append(f"drawtext=fontfile='{FONT_B}':textfile='{tfile('e0.txt', 'Elixir')}':fontsize=132:fontcolor=white:alpha='{ea}':"
         f"shadowcolor=0x00d5ff@0.55:shadowx=0:shadowy=0:borderw=3:bordercolor=0x00d5ff@0.35:x=(w-text_w)/2:y=h*0.33:enable='gte(t,{END_T})'")
f.append(f"drawtext=fontfile='{FONT_B}':textfile='{tfile('e1.txt', 'StatUpAI')}':fontsize=46:fontcolor=0x9fefff:alpha='{ea}':"
         f"borderw=2:bordercolor=black@0.5:x=(w-text_w)/2:y=h*0.33+165:enable='gte(t,{END_T})'")
f.append(f"drawtext=fontfile='{FONT_R}':textfile='{tfile('e2.txt', '양자·고전 하이브리드 AI 분석 자동화')}':fontsize=34:fontcolor=white:alpha='{ea}':"
         f"borderw=2:bordercolor=black@0.5:x=(w-text_w)/2:y=h*0.33+232:enable='gte(t,{END_T})'")
cap_chain = ",".join(f)

inputs = ["-i", src]
if still:
    parts, fc, idx = [], [], 1
    prev = 0
    for k in sorted(still):
        a0, a1 = bounds[k - 1], bounds[k]
        if a0 > prev:
            fc.append(f"[0:v]trim=start_frame={prev}:end_frame={a0},setpts=PTS-STARTPTS[p{len(parts)}]"); parts.append(f"[p{len(parts)}]")
        n = a1 - a0
        # fps=24 after the concat drops the very last frame when the short ends on a still (e.g. a still Elixir card):
        # give that last still one spare frame; the trim after fps cuts the total back to exactly bounds[-1].
        extra = 1 if a1 == bounds[-1] else 0
        img = os.path.join(img_dir, f"sf67_s{sid:02d}_k{k}.png" if k <= 5 else f"sf67_end{end_m}.png")
        inputs += ["-loop", "1", "-framerate", "24", "-t", f"{(n + 2 + extra) / 24:.4f}", "-i", img]  # 2 spare frames, trim cuts to n
        # Smooth push-in (same 3.5 % as before). zoompan rounded the crop to whole pixels every frame, which made the
        # picture jump by 1 px at irregular moments and looked like a shaking camera. perspective warps each frame
        # with 1/256 px precision instead, so the zoom glides. "in" counts input frames from 1.
        Z = f"(1+0.035*(in-1)/{n})"
        x0, y0 = f"W/2*(1-1/{Z})", f"H/2*(1-1/{Z})"
        x1, y2 = f"W-{x0}", f"H-{y0}"
        persp = (f"perspective=x0='{x0}':y0='{y0}':x1='{x1}':y1='{y0}':x2='{x0}':y2='{y2}':x3='{x1}':y3='{y2}'"
                 f":interpolation=cubic:sense=source:eval=frame")
        fc.append(f"[{idx}:v]scale=720:1280,format=yuv444p,{persp},"
                  f"trim=end_frame={n + extra},setpts=PTS-STARTPTS,format=yuv420p[p{len(parts)}]"); parts.append(f"[p{len(parts)}]")
        idx += 1; prev = a1
    if prev < bounds[-1]:
        fc.append(f"[0:v]trim=start_frame={prev},setpts=PTS-STARTPTS[p{len(parts)}]"); parts.append(f"[p{len(parts)}]")
    fc.append("".join(parts) + f"concat=n={len(parts)}:v=1:a=0,fps=24,trim=end_frame={bounds[-1]}[cat]")
    fc.append(f"[cat]{cap_chain}[v]")
    cmd = [FF, "-hide_banner", "-y", *inputs, "-filter_complex", ";".join(fc), "-map", "[v]", "-map", "0:a"]
else:
    cmd = [FF, "-hide_banner", "-y", *inputs, "-vf", cap_chain]
cmd += ["-c:v", "libx264", "-crf", "17", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst]
p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print(sid, "exit", p.returncode)
if p.returncode: print(p.stderr[-2500:])
