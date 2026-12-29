# -*- coding: utf-8 -*-
import json, os, sys, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import templates as TP

def all_specs():
    out = []
    for m in ("specs", "specs2", "specs3"):
        try:
            mod = importlib.import_module(m)
            out += mod.SPECS
        except ModuleNotFoundError:
            pass
    return sorted(out, key=lambda s: s[0])

def width(line):
    w = 0
    for ch in line:
        if ch == " ": w += 0.32
        elif ord(ch) < 128: w += 0.58
        else: w += 1.0
    return w

def validate(specs):
    errs = []
    ids = [s[0] for s in specs]
    if len(set(ids)) != len(ids): errs.append("dup ids")
    for sid, name, mus, scenes, caps in specs:
        if len(scenes) != 5 or len(caps) != 5: errs.append(f"{sid}: need 5 scenes/caps")
        for t, title, p in scenes:
            if t not in TP.T: errs.append(f"{sid}: bad template {t}")
            if len(title) > 24: errs.append(f"{sid}: long title {title}")
            try: TP.T[t](title=title, **p)
            except Exception as e: errs.append(f"{sid}: {t} {e}")
        for a, b in caps:
            for line in (a, b):
                w = width(line)
                if w > 20.0: errs.append(f"{sid}: long cap {w:.1f} {line}")
        txt = "".join(a + b for a, b in caps)
        if not any(w in txt for w in ("양자", "큐비트")): errs.append(f"{sid}: no quantum in captions")
        if "StatUpAI" not in txt and "스탯업" not in txt: errs.append(f"{sid}: no brand")
    return errs

def scene_prompts(spec):
    sid, name, mus, scenes, caps = spec
    return [TP.T[t](title=title, **p) for t, title, p in scenes]
