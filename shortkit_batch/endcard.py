"""키트 결과 mp4 뒤에 Elixir 끝 카드(기본 2초, 12-08 사용자 "2초로")를 잇는다 (12-08 사용자 요청 "매 편마다 끝 Elixir 카드를 붙혀").

  <sec_env python> -X utf8 endcard.py --mp4 <키트 결과.mp4> --id <편 번호> --out <완성.mp4> [--bgm <배경음만.flac>]

- 카드 그림: 예전 설계 그대로 statupai_shorts/scene_images/sf67_endM.png (M = 편 번호 % 3), 720x1280 으로 맞춤.
- 카드 글자: 예전 post.py 배치 그대로(Elixir 132px 굵게·하늘색 빛, 서비스 이름 46px, 설명 34px), 0.2초 동안 나타남.
  서비스 이름은 키트 규칙 4번 표기 StatUpAi 로 쓴다(예전 카드는 StatUpAI).
- 소리: --bgm 의 배경음만 flac 이 영상보다 길면 그 뒷부분을 이어 붙인다(영상 끝 0.4초의 실제 크기에 맞춰 키우거나 줄임).
  배경음이 영상 길이에서 끝나면 영상 끝 소리를 0.4초 동안 줄이고 카드는 무음으로 둔다.
- 영상은 원본과 같은 크기·fps 로 다시 인코딩(libx264 crf 17)하고, 원본의 메타데이터(워크플로)는 그대로 둔다.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import tempfile

FFDIR = r"C:\Users\shj04\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
FF, FP = os.path.join(FFDIR, "ffmpeg.exe"), os.path.join(FFDIR, "ffprobe.exe")
CARD_DIR = r"D:\Sam_261006\ComfyUI-MCP-\statupai_shorts\scene_images"
FONT_B = "C\\:/Windows/Fonts/malgunbd.ttf"
FONT_R = "C\\:/Windows/Fonts/malgun.ttf"
TEXTS = ("Elixir", "StatUpAi", "양자·고전 하이브리드 AI 분석 자동화")


def probe(path: str) -> dict:
    out = subprocess.run([FP, "-v", "error", "-print_format", "json", "-show_format", "-show_streams", path],
                         capture_output=True, text=True, encoding="utf-8", check=True).stdout
    d = json.loads(out)
    v = next((s for s in d["streams"] if s["codec_type"] == "video"), None)
    a = next((s for s in d["streams"] if s["codec_type"] == "audio"), None)
    info = {"dur": float(d["format"]["duration"])}
    if v:
        num, den = (int(x) for x in v["r_frame_rate"].split("/"))
        info.update(w=int(v["width"]), h=int(v["height"]), fps=num / den, fps_str=v["r_frame_rate"],
                    vdur=float(v.get("duration") or d["format"]["duration"]))
    if a:
        info.update(sr=int(a["sample_rate"]), ch=int(a["channels"]), adur=float(a.get("duration") or d["format"]["duration"]))
    return info


def pcm(path: str, start: float, dur: float, sr: int):
    """모노 float32 PCM 을 numpy 로 읽는다."""
    import numpy as np
    raw = subprocess.run([FF, "-v", "error", "-ss", f"{max(start, 0):.3f}", "-t", f"{dur:.3f}", "-i", path, "-ac", "1",
                          "-ar", str(sr), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, dtype=np.float32)


def rms(x) -> float:
    import numpy as np
    return float(np.sqrt(np.mean(np.square(x)))) if len(x) else 0.0


def tfile(work: str, name: str, text: str) -> str:
    p = os.path.join(work, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    return p.replace("\\", "/").replace(":", "\\:")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mp4", required=True)
    ap.add_argument("--id", type=int, required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--bgm", default="")
    ap.add_argument("--sec", type=float, default=2.0)   # 사용자 12-08 17:3x: 끝 Elixir 카드 2초
    ap.add_argument("--fade", type=float, default=0.2)
    a = ap.parse_args()

    m = probe(a.mp4)
    if "w" not in m or "sr" not in m:
        sys.exit(f"영상 또는 소리 줄기가 없음: {a.mp4}")
    W, H, fps, sr = m["w"], m["h"], m["fps"], m["sr"]
    n_card = max(1, round(a.sec * fps))
    sec = n_card / fps
    D = m["dur"]
    card = os.path.join(CARD_DIR, f"sf67_end{a.id % 3}.png")
    work = tempfile.mkdtemp(prefix="endcard_")

    # 카드 소리
    mode, gain, use = "silence", 0.0, 0.0
    if a.bgm and os.path.exists(a.bgm):
        b = probe(a.bgm)
        use = min(sec, b.get("adur", 0) - D)   # 배경음만 flac 이 영상보다 남은 만큼(보통 1.5초 남짓)을 카드에 이어 씀
        if use >= 0.5:
            tail_main = pcm(a.mp4, D - 0.4, 0.4, sr)
            tail_bgm = pcm(a.bgm, D - 0.4, 0.4, sr)
            rb = rms(tail_bgm)
            if rb > 1e-5:
                gain = min(4.0, rms(tail_main) / rb)
                mode = "bgm"
    y = "h*0.33"
    ea = f"if(lt(t,{a.fade}),t/{a.fade},1)"
    t0, t1, t2 = (tfile(work, f"e{i}.txt", s) for i, s in enumerate(TEXTS))
    cardv = (f"[1:v]scale={W}:{H},setsar=1,fps={m['fps_str']},format=yuv420p,"
             f"drawtext=fontfile='{FONT_B}':textfile='{t0}':fontsize=132:fontcolor=white:alpha='{ea}':"
             f"shadowcolor=0x00d5ff@0.55:shadowx=0:shadowy=0:borderw=3:bordercolor=0x00d5ff@0.35:x=(w-text_w)/2:y={y},"
             f"drawtext=fontfile='{FONT_B}':textfile='{t1}':fontsize=46:fontcolor=0x9fefff:alpha='{ea}':"
             f"borderw=2:bordercolor=black@0.5:x=(w-text_w)/2:y={y}+165,"
             f"drawtext=fontfile='{FONT_R}':textfile='{t2}':fontsize=34:fontcolor=white:alpha='{ea}':"
             f"borderw=2:bordercolor=black@0.5:x=(w-text_w)/2:y={y}+232,"
             f"trim=end_frame={n_card},setpts=PTS-STARTPTS[cv]")
    lay = "stereo" if m["ch"] == 2 else "mono"
    inputs = [FF, "-y", "-v", "error", "-i", a.mp4, "-loop", "1", "-framerate", m["fps_str"], "-t", f"{sec + 0.5:.3f}", "-i", card]
    if mode == "bgm":
        inputs += ["-i", a.bgm]
        ca = (f"[2:a]atrim=start={D:.4f}:end={D + use:.4f},asetpts=PTS-STARTPTS,aresample={sr},"
              f"aformat=sample_fmts=fltp:channel_layouts={lay},volume={gain:.4f},"
              f"afade=t=out:st={max(use - 0.6, 0):.3f}:d={min(0.6, use):.3f},apad=whole_dur={sec:.4f},atrim=end={sec:.4f}[ca]")
        ma = f"[0:a]aresample={sr},aformat=sample_fmts=fltp:channel_layouts={lay}[ma]"
    else:
        ca = f"anullsrc=r={sr}:cl={lay},atrim=end={sec:.4f},aformat=sample_fmts=fltp:channel_layouts={lay}[ca]"
        ma = (f"[0:a]aresample={sr},aformat=sample_fmts=fltp:channel_layouts={lay},"
              f"afade=t=out:st={max(D - 0.4, 0):.3f}:d=0.4[ma]")
    fc = ";".join([f"[0:v]setsar=1,format=yuv420p[mv]", cardv, ma, ca, "[mv][ma][cv][ca]concat=n=2:v=1:a=1[v][a]"])
    cmd = inputs + ["-filter_complex", fc, "-map", "[v]", "-map", "[a]", "-map_metadata", "0",
                    "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", a.out]
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    subprocess.run(cmd, check=True)
    o = probe(a.out)
    print(json.dumps({"out": a.out, "card": os.path.basename(card), "audio": mode, "gain": round(gain, 3),
                      "bgm_used_sec": round(use, 3) if mode == "bgm" else 0, "in_sec": round(D, 3), "out_sec": round(o["dur"], 3), "card_sec": round(sec, 3),
                      "size": f"{o.get('w')}x{o.get('h')}", "fps": o.get("fps_str")}, ensure_ascii=False))


if __name__ == "__main__":
    main()
