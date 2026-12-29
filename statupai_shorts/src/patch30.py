# -*- coding: utf-8 -*-
import shutil
def patch(fn, reps):
    t = open(fn, encoding="utf-8").read()
    shutil.copy2(fn, fn.replace(".py", "_pre_30.py"))
    for a, b in reps:
        assert t.count(a) == 1, (fn, a[:60], t.count(a))
        t = t.replace(a, b)
    open(fn, "w", encoding="utf-8").write(t); print("patched", fn)

patch("templates.py", [("FRAMES = [113, 97, 97, 97, 121, 73]",
'''# Shot lengths in frames at 24 fps: scenes 1-5, then the Elixir card. LTX needs 8n+1 frames per shot.
FRAMES_25 = [113, 97, 97, 97, 121, 73]     # until 12-08: 598 frames = 24.9 s, Elixir card 3 s
FRAMES_30 = [145, 129, 129, 129, 161, 25]  # from 12-08: 718 frames = 29.9 s, scenes x1.32 (same shares), Elixir card 1 s
FRAMES = FRAMES_30                          # new shorts


def frames_for(total):
    """Shot layout of a story or finished video from its frame count, so the old 25 s shorts keep their own timing."""
    for fr in (FRAMES_30, FRAMES_25):
        if abs(sum(fr) - total) <= 2:
            return fr
    raise ValueError(f"no shot layout has {total} frames")


def frames_of(path):
    import imageio_ffmpeg
    return frames_for(imageio_ffmpeg.count_frames_and_secs(path)[0])''')])

patch("post.py", [
("usage: python post.py <id> <story.mp4> <out.mp4> [--still k,k] [--img_dir DIR]\n--still k: replace scene k's picture with its approved still image (slow, sub-pixel smooth push-in), keep the sound.",
 "usage: python post.py <id> <story.mp4> <out.mp4> [--still k,k] [--img_dir DIR] [--end M]\n--still k: replace scene k's picture with its approved still image (slow, sub-pixel smooth push-in), keep the sound.\n           k=6 is the Elixir card: its still is sf67_endM.png (M defaults to id % 3, as in build_sf.py).\nShot timing comes from the story video's frame count (25 s or 30 s layout, templates.frames_for)."),
('img_dir = args[args.index("--img_dir") + 1] if "--img_dir" in args else "chosen"',
 'img_dir = args[args.index("--img_dir") + 1] if "--img_dir" in args else "chosen"\nend_m = int(args[args.index("--end") + 1]) if "--end" in args else sid % 3'),
("bounds = [0]\nfor f in TP.FRAMES: bounds.append(bounds[-1] + f)",
 "FR = TP.frames_of(src)\nbounds = [0]\nfor f in FR: bounds.append(bounds[-1] + f)"),
("END_T = round(bounds[5] / fps + 0.18, 2)\nea = f\"if(lt(t,{END_T}),0,if(lt(t,{END_T + 0.6}),(t-{END_T})/0.6,1))\"",
 "# Elixir card text. 25 s layout: 3 s card, text fades in over 0.6 s from 0.18 s in (kept for re-renders).\n"
 "# 30 s layout: 1 s card, text comes in with the cut and is fully shown after 0.2 s.\n"
 "END_IN, END_FADE = (0.18, 0.6) if FR == TP.FRAMES_25 else (0.0, 0.2)\n"
 "END_T = round(bounds[5] / fps + END_IN, 3)\n"
 "ea = f\"if(lt(t,{END_T}),0,if(lt(t,{END_T + END_FADE}),(t-{END_T})/{END_FADE},1))\""),
('        img = os.path.join(img_dir, f"sf67_s{sid:02d}_k{k}.png")',
 '        img = os.path.join(img_dir, f"sf67_s{sid:02d}_k{k}.png" if k <= 5 else f"sf67_end{end_m}.png")'),
])

for fn in ("vcompare.py", "vstrip.py"):
    patch(fn, [("for f in TP.FRAMES: b.append(b[-1] + f)", "for f in TP.frames_of(src): b.append(b[-1] + f)")])

patch("shake.py", [
("import numpy as np\n", "import numpy as np\nimport templates as TP\n"),
("FR = [113, 97, 97, 97, 121, 73]\nBOUNDS = np.cumsum([0] + FR)\n",
 "FR = TP.FRAMES_25            # layout of the last measured video (set per file in measure)\nBOUNDS = np.cumsum([0] + FR)\n"),
("    d = np.array(d)\n    out = []\n",
 "    d = np.array(d)\n    global FR, BOUNDS\n    FR = TP.frames_for(len(d))  # 25 s or 30 s layout from the frame count\n    BOUNDS = np.cumsum([0] + FR)\n    out = []\n"),
])

patch("same_check.py", [
("import json, subprocess, numpy as np\n", "import json, subprocess, numpy as np\nimport templates as TP\n"),
("FR = [113, 97, 97, 97, 121, 73]; B = np.cumsum([0] + FR)\n", ""),
("    st = [int(k) for k in log[sid][\"still\"]]\n",
 "    B = np.cumsum([0] + TP.frames_for(len(a)))  # 25 s or 30 s layout\n    st = [int(k) for k in log[sid][\"still\"]]\n"),
])

patch("make_plan_html.py", [
("16편 × 약 25초 · 2026-12-08 수정 (양자 인지 4편 넣음) · 아직 생성 전",
 "16편 × 약 30초 · 2026-12-08 수정 (양자 인지 4편 넣음, 길이 30초·끝 카드 1초) · 양자 인지 4편은 25초판으로 완성, 나머지 생성 전"),
("<div class='box'><h3>앞선 초안에서 바뀐 점</h3><ul>",
 "<div class='box'><h3>앞선 초안에서 바뀐 점</h3><ul><li><b>12-08</b>: 길이 약 25초 → <b>약 30초</b> (장면 1~5를 같은 비율로 1.32배), 끝 Elixir 카드 3초 → <b>1초</b></li>"),
])
