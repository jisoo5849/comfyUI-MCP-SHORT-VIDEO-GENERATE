"""생성된 편의 목소리가 tts_pick 이 고른 후보와 같은지, 어색한 쉼이 남았는지 확인한다(12-21).

- 완성 목소리 파일(shorts_kit_voice_*.flac)에서 컷마다 대사 구간을 잘라 고른 후보(preprod/<편>/tts/cutNN.flac)와 맞대 본다.
  - 컷 시작 = 앞 컷 프레임 합 / fps, 컷 프레임 = 4·올림((대사+여유)·fps/4)+1 (키트 fix_voice.cut_info 와 같은 식).
  - 16kHz 로 바꾼 두 소리의 상관(어긋남 ±0.3초 안에서 가장 큰 값)이 0.95 이상이면 같은 목소리로 본다(EP.08 시험: 0.98~1.0).
- 잘라 낸 구간을 tts_phrasing.analyze 로 다시 들어 어색한 쉼(! = 어색, ? = 애매)을 보인다.
사용(whisper 가상환경):
  python -X utf8 redo/check_voice.py --sid er13 --voice <완성 목소리 flac> [--workflow <보낸 API json>]
"""
import argparse
import json
import math
import re
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import tts_phrasing as tp  # noqa: E402

KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")
LINE = re.compile(r"^\s*(\d+)\s*\|([^|]*)\|[^|]*\|[^|]*\|\s*([0-9.]+)\s*$")
SR = 16000


def pcm(path, ss=None, t=None):
    cmd = ["ffmpeg", "-v", "error"]
    if ss is not None:
        cmd += ["-ss", f"{max(ss, 0):.3f}"]
    if t is not None:
        cmd += ["-t", f"{t:.3f}"]
    cmd += ["-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, dtype=np.float32)


def best_corr(seg, cand):
    """seg 안에서 cand 와 가장 잘 맞는 자리의 정규화 상관."""
    n = len(cand)
    if len(seg) < n:
        seg = np.pad(seg, (0, n - len(seg)))
    m = 1 << math.ceil(math.log2(len(seg) + n))
    xc = np.fft.irfft(np.fft.rfft(seg, m) * np.conj(np.fft.rfft(cand, m)), m)[: len(seg) - n + 1]
    k = int(np.argmax(xc))
    win = seg[k: k + n]
    den = math.sqrt(float(np.dot(win, win)) * float(np.dot(cand, cand))) or 1.0
    return float(np.dot(win, cand)) / den, k / SR


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sid", required=True)
    ap.add_argument("--voice", required=True)
    ap.add_argument("--workflow", default=str(KIT / "output" / "elx_js" / "workflows" / "shorts_kit_api_hub_lite_nosub.json"))
    a = ap.parse_args()
    pre = KIT / "output" / "preprod" / a.sid
    api = json.loads(Path(a.workflow).read_text(encoding="utf-8"))
    pad, fps = float(api["15"]["inputs"]["value"]), float(api["21:304"]["inputs"]["value"])
    rows = [m for m in (LINE.match(x) for x in (pre / "cutlist.txt").read_text(encoding="utf-8").splitlines()) if m]
    picks = {}
    pf = pre / "tts_picks.json"
    if pf.exists():
        picks = {c["no"]: c for c in json.loads(pf.read_text(encoding="utf-8"))["cuts"]}
    start, bad_total, diff = 0.0, 0, []
    with tempfile.TemporaryDirectory() as td:
        for m in rows:
            n, sub, sec = int(m.group(1)), m.group(2).strip(), float(m.group(3))
            frames = 4 * math.ceil((sec + pad) * fps / 4) + 1
            up, _, down = sub.partition("/")
            raw = f"{up.strip()} {down.strip()}".strip()
            cand = pre / "tts" / f"cut{n:02d}.flac"
            corr, lag = (float("nan"), 0.0)
            if cand.exists():
                corr, lag = best_corr(pcm(a.voice, start - 0.3, sec + 0.6), pcm(cand))
            seg = Path(td) / f"c{n:02d}.flac"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{start:.3f}", "-t", f"{sec + 0.15:.3f}", "-i", a.voice, str(seg)],
                           check=True)
            r = tp.analyze(seg, raw, tp.classify(raw))
            bad_total += r["bad"]
            same = corr >= 0.95   # 같은 시드면 0.98~1.0(허브 후처리로 조금 다름), 다른 시드면 훨씬 낮음
            if not same:
                diff.append(n)
            seed = picks.get(n, {}).get("seed", "-")
            print(f"컷 {n:2d} 시드 {seed} | 고른 후보와 상관 {corr:.4f}(어긋남 {lag - 0.3:+.3f}초) {'같음' if same else '다름'} | "
                  f"쉼: {r['heard']}", flush=True)
            start += frames / fps
    print(f"끝: 고른 후보와 다른 컷 {diff or '없음'}, 어색한 쉼(!) {bad_total}곳")
    sys.exit(1 if diff or bad_total else 0)


if __name__ == "__main__":
    main()
