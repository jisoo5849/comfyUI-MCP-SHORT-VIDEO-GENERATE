"""컷별 음성 후보 고르기 — 어색하게 끊어 읽지 않는 음성을 시드로 고른다(12-21 사용자 "띄어읽기 어색한 부분 고쳐 주고 앞으로 나올 영상에 적용").

  <whisper venv python> -X utf8 tts_pick.py --sid er08 [--workflow <보낼 워크플로우>] [--per-round 4] [--rounds 3]

순서
1. 키트 컷 목록(output/preprod/<sid>/cutlist.txt)에서 컷마다 TTS 가 읽을 글을 워크플로우와 똑같이 만든다
   (자막 윗줄 + ' ' + 아랫줄 → rules/pronunciation.json 읽기 고침).
2. 컷마다 시드 7000+컷+100·j (j=0 은 키트 기본 시드)로 음성 후보를 만든다. 노드·값은 보낼 워크플로우의 컷 칸 TTS 노드와 같게
   (온도 0.9 등), 허브에 한 번에 보낸다(모델은 한 번만 올림, 끝나면 작은 요청으로 내림).
3. 후보마다 tts_phrasing.analyze 로 점수(어색한 쉼·받아쓰기 일치·길이)를 매기고, 가장 좋은 후보를 고른다.
   어색한 쉼(B)이 남은 컷만 다음 묶음 시드로 다시(최대 --rounds 번).
4. 고른 음성을 tts/cutNN.flac 로 두고(처음 것은 tts/cutNN_base.flac), cutlist.txt 의 대사 길이를 그 음성 길이로 바꾸고,
   tts_picks.json 에 컷별 시드를 남긴다. screen_prep.py 가 이 파일을 보고 보낼 워크플로우의 컷별 TTS 시드를 바꾼다.
같은 시드·같은 글·같은 값이면 같은 음성이 나온다(키트 길이 재기도 이것을 전제로 함). 기본 시드 후보 길이가 키트 측정값과
다르면 '결정성 의심'으로 알린다.
"""
import argparse
import importlib.util
import json
import os
import re
import shutil
import struct
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import tts_phrasing as tp  # noqa: E402

KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")
NO_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))
LINE = re.compile(r"^(\s*(\d+)\s*\|[^|]*\|[^|]*\|[^|]*\|\s*)([0-9.]+)(\s*)$")


def kit_settings():
    spec = importlib.util.spec_from_file_location("kit_rw", KIT / "tools" / "run_workflow.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.settings()


def flac_seconds(raw: bytes) -> float:  # 키트 preprod/to_cutlist.py 와 같은 계산
    si = raw[8:8 + 34]
    rate = (si[10] << 12) | (si[11] << 4) | (si[12] >> 4)
    total = ((si[13] & 0x0F) << 32) | struct.unpack(">I", si[14:18])[0]
    return total / rate


class Hub:
    def __init__(self):
        p = kit_settings()
        self.url = p["comfyui_url"].rstrip("/")
        self.key = os.environ.get(p.get("comfyui_api_key_env") or "", "")

    def req(self, path, body=None, timeout=60, raw=False):
        hdr = {"Content-Type": "application/json"}
        if self.key:
            hdr["Authorization"] = "Bearer " + self.key
        r = urllib.request.Request(self.url + path, json.dumps(body).encode() if body is not None else None, hdr)
        with NO_PROXY.open(r, timeout=timeout) as resp:
            data = resp.read()
        return data if raw else json.loads(data.decode("utf-8") or "{}")

    def run(self, graph, client, limit=3600):
        pid = self.req("/prompt", {"prompt": graph, "client_id": client})["prompt_id"]
        t0, last = time.time(), 0
        while time.time() - t0 < limit:
            h = self.req(f"/history/{pid}").get(pid)
            st = (h or {}).get("status") or {}
            if st.get("completed") or st.get("status_str") == "error":
                if st.get("status_str") != "success":
                    raise RuntimeError("허브 실행 실패: " + json.dumps(st, ensure_ascii=False)[:800])
                return h
            if time.time() - last > 120:
                last = time.time()
                q = self.req("/queue")
                ahead = len(q.get("queue_running") or []) + len(q.get("queue_pending") or [])
                print(f"  허브 대기·실행 중 {round((time.time() - t0) / 60)}분째 (대기열 {ahead}개)", flush=True)
            time.sleep(5)
        raise TimeoutError(f"{limit}초 안에 안 끝남: {pid}")

    def download(self, f):
        q = urllib.parse.urlencode({"filename": f["filename"], "subfolder": f.get("subfolder", ""), "type": f.get("type", "output")})
        return self.req("/view?" + q, raw=True, timeout=120)


def tts_text(sub: str, rules) -> tuple:
    """워크플로우 컷 칸과 같은 방법: 윗줄('/' 앞) + ' ' + 아랫줄('/' 뒤) → 읽기 고침. (고치기 전 글, 고친 뒤 글)"""
    m1, m2 = re.search(r"^\s*(.*?)\s*/", sub), re.search(r"/\s*(.*?)\s*$", sub)
    raw = (m1.group(1) if m1 else "") + " " + (m2.group(1) if m2 else "")
    say = raw
    for r in rules:
        say = re.sub(r["pattern"], r["replace"], say, flags=re.I if r.get("case_insensitive", True) else 0)
    return raw, say


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--sid", required=True)
    ap.add_argument("--workflow", default=str(KIT / "workflows" / "shorts_kit_api_hub_lite.json"))
    ap.add_argument("--per-round", type=int, default=4)
    ap.add_argument("--rounds", type=int, default=3)
    ap.add_argument("--cuts", default="", help="이 컷만(예: 3,5). 비우면 모두")
    ap.add_argument("--no-base-first", action="store_true", help="키트 목소리를 먼저 보지 않고 모든 컷 후보를 만듦(12-21 er13 방식)")
    a = ap.parse_args()

    pre = KIT / "output" / "preprod" / a.sid
    cl_p = pre / "cutlist.txt"
    lines = cl_p.read_text(encoding="utf-8").splitlines()
    rows = {}
    for i, ln in enumerate(lines):
        m = LINE.match(ln)
        if m:
            rows[int(m.group(2))] = {"line": i, "sub": ln.split("|")[1].strip(), "sec0": float(m.group(3))}
    rules = json.loads((KIT / "rules" / "pronunciation.json").read_text(encoding="utf-8")).get("rules", [])
    wf = json.loads(Path(a.workflow).read_text(encoding="utf-8"))
    tk = next(k for k, v in wf.items() if v["class_type"] == "FB_Qwen3TTSCustomVoice")
    base = {k: v for k, v in wf[tk]["inputs"].items() if not isinstance(v, list)}
    instruct = wf["14"]["inputs"]["value"]
    pre_cfg = json.loads((KIT / "preprod" / "config" / "preprod_defaults.json").read_text(encoding="utf-8"))["tts"]
    if pre_cfg.get("instruct") != instruct:
        print("주의: 키트 길이 재기 instruct 와 워크플로우 instruct 가 다름 → 워크플로우 값으로 만듦", flush=True)
    want = [int(x) for x in a.cuts.split(",") if x] or sorted(rows)
    for n in rows:
        rows[n]["raw"], rows[n]["say"] = tts_text(rows[n]["sub"], rules)
        rows[n]["cls"] = tp.classify(rows[n]["raw"])
        rows[n]["cands"] = {}

    hub = Hub()
    cand_dir = pre / "tts_cand"
    cand_dir.mkdir(exist_ok=True)
    todo = list(want)
    if not a.no_base_first:   # 12-21: 키트 길이 재기 목소리(시드 7000+컷)가 이미 괜찮으면 후보를 만들지 않음(허브 TTS 시간 절약)
        ok = []
        for n in todo:
            f = pre / "tts" / f"cut{n:02d}_base.flac"
            f = f if f.exists() else pre / "tts" / f"cut{n:02d}.flac"
            if not f.exists():
                continue
            r = tp.analyze(f, rows[n]["raw"], rows[n]["cls"])
            r.update(seed=7000 + n, sec=round(flac_seconds(f.read_bytes()), 2), file=str(f))
            rows[n]["cands"][7000 + n] = r
            if not (r["bad"] or r["mid"] or r["sim"] < 0.8):
                ok.append(n)
            print(f"  컷 {n:2d}: 키트 목소리 {'그대로 씀' if n in ok else '후보 필요'} 점수 {r['cost']:5.1f} | {r['heard']}", flush=True)
        todo = [n for n in todo if n not in ok]
    for rnd in range(a.rounds):
        if not todo:
            break
        seeds = {n: [sd for sd in (7000 + n + 100 * j for j in range(rnd * a.per_round, (rnd + 1) * a.per_round))
                     if sd not in rows[n]["cands"]] for n in todo}
        graph = {}
        for n in todo:
            for sd in seeds[n]:
                inp = dict(base, text=rows[n]["say"], seed=sd, instruct=instruct, unload_model_after_generate=False)
                graph[f"t{n}_{sd}"] = {"class_type": "FB_Qwen3TTSCustomVoice", "inputs": inp}
                graph[f"a{n}_{sd}"] = {"class_type": "SaveAudio", "inputs": {"audio": [f"t{n}_{sd}", 0],
                                                                              "filename_prefix": f"shortkit/tts_pick/{a.sid}/c{n:02d}_s{sd}"}}
        if not any(seeds.values()):
            break
        print(f"[{rnd + 1}차] 컷 {todo} × 시드 {a.per_round}개 = 음성 {len(graph) // 2}개 만들기 {time.strftime('%H:%M:%S')}", flush=True)
        t0 = time.time()
        try:
            h = hub.run(graph, f"tts_pick_{a.sid}")
        finally:
            try:   # 모델 내리기(공용 GPU)
                hub.run({"1": {"class_type": "FB_Qwen3TTSCustomVoice", "inputs": dict(base, text="네.", seed=1 + rnd, instruct=instruct,
                                                                                         unload_model_after_generate=True)},
                         "2": {"class_type": "PreviewAudio", "inputs": {"audio": ["1", 0]}}}, f"tts_pick_{a.sid}_unload", limit=900)
            except Exception as ex:  # noqa: BLE001
                print(f"  모델 내리기 요청 실패(무시): {ex}", flush=True)
        print(f"  허브 {round(time.time() - t0)}초", flush=True)
        for nid, out in (h.get("outputs") or {}).items():
            m = re.match(r"a(\d+)_(\d+)$", nid)
            files = [f for v in out.values() if isinstance(v, list) for f in v if isinstance(f, dict) and f.get("filename")]
            if not m or not files:
                continue
            n, sd = int(m.group(1)), int(m.group(2))
            raw = hub.download(files[0])
            f = cand_dir / f"cut{n:02d}_s{sd}.flac"
            f.write_bytes(raw)
            r = tp.analyze(f, rows[n]["raw"], rows[n]["cls"])
            r.update(seed=sd, sec=round(flac_seconds(raw), 2), file=str(f))
            rows[n]["cands"][sd] = r
        nxt = []
        for n in todo:
            cs = rows[n]["cands"]
            if not cs:
                print(f"  컷 {n}: 후보를 못 받음", flush=True)
                continue
            mn = min(c["dur"] for c in cs.values())
            for c in cs.values():
                c["score"] = round(c["cost"] + 0.5 * (c["dur"] - mn), 2)
            best = min(cs.values(), key=lambda c: c["score"])
            print(f"  컷 {n:2d}: 고름 s{best['seed']} 점수 {best['score']:5.1f} (후보 {len(cs)}개 중, 기본 s{7000 + n} "
                  f"{cs.get(7000 + n, {}).get('score', '-')}) | {best['heard']}", flush=True)
            if best["bad"] or best["mid"] or best["sim"] < 0.8:
                nxt.append(n)
        todo = nxt

    # 결과 쓰기
    tts_dir = pre / "tts"
    picks = []
    for n in sorted(rows):
        cs = rows[n]["cands"]
        if not cs:
            picks.append({"no": n, "seed": 7000 + n, "sec": rows[n]["sec0"], "note": "후보 없음 → 키트 기본"})
            continue
        for c in cs.values():   # 키트 목소리를 그대로 쓴 컷은 차례를 안 거쳐 score 가 없음
            c.setdefault("score", c["cost"])
        best = min(cs.values(), key=lambda c: c["score"])
        b0 = cs.get(7000 + n)
        if b0 and abs(b0["sec"] - rows[n]["sec0"]) > 0.02 and n in want:
            print(f"  주의 컷 {n}: 기본 시드 후보 길이 {b0['sec']} ≠ 키트 측정 {rows[n]['sec0']} (결정성 의심 또는 읽는 글이 다름)", flush=True)
        src = tts_dir / f"cut{n:02d}.flac"
        keep = tts_dir / f"cut{n:02d}_base.flac"
        if src.exists() and not keep.exists():
            shutil.copy2(src, keep)
        if Path(best["file"]).resolve() != src.resolve():   # 키트 목소리를 그대로 쓰면 복사할 것 없음
            shutil.copy2(best["file"], src)
        ln = lines[rows[n]["line"]]
        lines[rows[n]["line"]] = LINE.sub(lambda m: f"{m.group(1)}{best['sec']:.2f}{m.group(4)}", ln)
        picks.append({"no": n, "seed": best["seed"], "sec": best["sec"], "score": best["score"], "heard": best["heard"],
                      "pauses": best["pauses"], "asr": best["asr"],
                      "base": ({"score": b0["score"], "heard": b0["heard"], "sec": b0["sec"]} if b0 else None),
                      "cands": {str(k): {"score": v["score"], "sec": v["sec"], "bad": v["bad"]} for k, v in sorted(cs.items())}})
    cl_p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    cj = pre / "cutlist.json"   # 키트 길이 재기 기록도 같은 값으로(생성·자막은 cutlist.txt 를 씀)
    if cj.exists():
        d = json.loads(cj.read_text(encoding="utf-8"))
        bypick = {p["no"]: p for p in picks}
        for c in d.get("cuts", []):
            pk = bypick.get(c.get("no"))
            if pk and pk["seed"] != (c.get("speech") or {}).get("seed"):
                c.setdefault("speech", {}).update(sec=pk["sec"], seed=pk["seed"], source="tts_pick")
                c["line"] = lines[rows[c["no"]]["line"]]
                c["_tts_pick"] = "12-21 띄어읽기: tts_pick.py 가 고른 시드(cut_seconds·frames 는 키트 길이 재기 때 값)"
        cj.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
    out = {"sid": a.sid, "made": time.strftime("%Y-%m-%d %H:%M:%S"), "workflow": Path(a.workflow).name,
           "tts": dict(base, instruct=instruct), "cuts": picks}
    (pre / "tts_picks.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    changed = [p["no"] for p in picks if p["seed"] != 7000 + p["no"]]
    print(f"끝: 시드 바꾼 컷 {changed or '없음'} → {pre / 'tts_picks.json'}", flush=True)


if __name__ == "__main__":
    main()
