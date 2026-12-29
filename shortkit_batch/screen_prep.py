"""화면 실행 준비: 키트 run_workflow.py --dry-run 으로 검사하고, 보낼 워크플로우(API)를 허브 작업공간 userdata 에 올린다.

  <sec_env python> -X utf8 screen_prep.py --name <s01 같은 이름> --cutlist <cutlist.txt> --plan <기획.json>

- 키트 6단계 B(--dry-run)와 같은 검사(컷 목록 형식·영상 합계·6초 넘는 컷)를 키트 도구 그대로 돌린다. 생성은 하지 않는다.
- --dry-run 이 키트 output/<이름표>/runs/<시각>_api.json 에 남긴 '보낼 워크플로우'를 허브 userdata
  shortkit/queue/<이름>_api.json 으로 올린다. 화면(앱 안 브라우저)에서 이 파일을 읽어 노드 10·11·474 값을 넣고 실행한다.
- 중계는 경로의 %2F 를 풀어 버리므로 %252F 로 보낸다.
- 12-21: 컷 목록 옆에 tts_picks.json(tts_pick.py, 띄어읽기 고른 목소리)이 있으면 컷별 TTS 시드를 그 값으로 바꿔 올린다.
출력 마지막 줄: JSON {name, api_local, remote, total_line, warnings, tts_picks}
"""
import argparse
import json
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")
RELAY = "http://127.0.0.1:8190"
KIT_PY = r"C:\Python314\python.exe"   # 키트 도구는 키트가 쓰는 python(3.14)으로
# 허브(essentials 9d9f4be)는 DrawText+ 에 direction 이 필수 → 키트 원본은 두고 direction=ltr 만 넣은 사본을 쓴다(CHANGELOG v0.1.1)
HUB_API = KIT / "workflows" / "shorts_kit_api_hub.json"
# 12-08 사용자 "앞으로 LTX 2.5 distilled로": runs/i2v.json {"workflow": "<경로>"} 가 있으면 그 워크플로(LTX 사본)를 쓴다.
# 파일로 두는 까닭: 돌고 있는 gen_driver 를 멈추지 않고 다음 편부터 갈아타려고.
I2V_CHOICE = Path(__file__).resolve().parent / "runs" / "i2v.json"


def default_workflow() -> str:
    if I2V_CHOICE.exists():
        return json.loads(I2V_CHOICE.read_text(encoding="utf-8"))["workflow"]
    return str(HUB_API)
NO_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def put_userdata(rel: str, data: bytes) -> dict:
    path = rel.replace("/", "%252F")
    req = urllib.request.Request(f"{RELAY}/api/userdata/{path}?overwrite=true&full_info=true", data=data, method="POST",
                                 headers={"Content-Type": "application/octet-stream"})
    with NO_PROXY.open(req, timeout=60) as r:
        return json.loads(r.read().decode("utf-8") or "{}")


TTS_CLASS = "FB_Qwen3TTSCustomVoice"


def apply_tts_picks(api: dict, cutlist: Path) -> dict:
    """12-21 띄어읽기: tts_pick.py 가 고른 컷별 TTS 시드(컷 목록 옆 tts_picks.json)를 보낼 워크플로우의 컷 칸 TTS 노드에 넣는다.
    컷 칸 P 의 컷 번호는 P:301, TTS 노드는 P:361. 고를 때 쓴 TTS 값(온도 등)이 이 워크플로우와 다르면 같은 목소리가 안 나오므로 멈춘다."""
    pf = cutlist.with_name("tts_picks.json")
    if not pf.exists():
        return {}
    picks = json.loads(pf.read_text(encoding="utf-8"))
    seeds = {c["no"]: c["seed"] for c in picks["cuts"]}
    used = picks.get("tts") or {}
    out = {}
    for k, v in api.items():
        if v.get("class_type") != TTS_CLASS or ":" not in k:
            continue
        no = (api.get(k.split(":")[0] + ":301") or {}).get("inputs", {}).get("value")
        if no not in seeds:
            continue
        for key, val in v["inputs"].items():
            if key in ("seed", "text", "instruct", "unload_model_after_generate") or isinstance(val, list):
                continue
            if key in used and used[key] != val:
                sys.exit(f"tts_picks.json 을 만들 때의 TTS 값 {key}={used[key]} 가 이 워크플로우({val})와 다름 → tts_pick.py 를 이 워크플로우로 다시")
        v["inputs"]["seed"] = seeds[no]
        out[no] = seeds[no]
    return out


def past_cutoff() -> str:
    """runs/cutoff.json {"until": "YYYY-MM-DD HH:MM", "margin_min": 15} — 마감 전 margin 분 안이면 새 편을 올리지 않는다."""
    import datetime as dt
    p = Path(__file__).resolve().parent / "runs" / "cutoff.json"
    if not p.exists():
        return ""
    c = json.loads(p.read_text(encoding="utf-8"))
    until = dt.datetime.strptime(c["until"], "%Y-%m-%d %H:%M")
    if dt.datetime.now() + dt.timedelta(minutes=c.get("margin_min", 15)) > until:
        return f"마감 {c['until']}(생성 약 {c.get('margin_min', 15)}분 여유) 지남 → 새 편을 올리지 않음"
    return ""


def main():
    stop = past_cutoff()
    if stop:
        sys.exit(stop)
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--cutlist", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--workflow", default=None, help="보낼 API 워크플로(기본: runs/i2v.json 의 것, 없으면 허브 Wan 사본)")
    a = ap.parse_args()
    wf = a.workflow or default_workflow()
    r = subprocess.run([KIT_PY, "-X", "utf8", str(KIT / "tools" / "run_workflow.py"), "--cutlist", a.cutlist,
                        "--plan", a.plan, "--workflow", wf, "--dry-run"], capture_output=True, text=True, encoding="utf-8", cwd=str(KIT))
    print(r.stdout.rstrip())
    if r.returncode != 0:
        print(r.stderr.rstrip(), file=sys.stderr)
        sys.exit(1)
    m = re.search(r"보낼 워크플로우 저장: (\S+)", r.stdout)
    if not m:
        sys.exit("보낼 워크플로우 파일 경로를 찾지 못함")
    api_local = KIT / m.group(1)
    api = json.loads(api_local.read_text(encoding="utf-8"))
    picked = apply_tts_picks(api, Path(a.cutlist))
    if picked:   # 실제로 보낸 것과 로컬 기록이 같도록 로컬 파일도 고쳐 둔다
        api_local.write_text(json.dumps(api, ensure_ascii=False, indent=1), encoding="utf-8")
        print("TTS 시드(tts_picks.json):", {n: picked[n] for n in sorted(picked)})
    remote = f"shortkit/queue/{a.name}_api.json"
    info = put_userdata(remote, json.dumps(api, ensure_ascii=False).encode("utf-8"))
    total = next((ln for ln in r.stdout.splitlines() if ln.startswith("영상 합계")), "")
    warns = [ln for ln in r.stdout.splitlines() if ln.startswith("경고")]
    print(json.dumps({"name": a.name, "api_local": str(api_local), "remote": remote, "remote_size": info.get("size"),
                      "total_line": total, "warnings": warns, "workflow": Path(wf).name,
                      "tts_picks": {str(n): picked[n] for n in sorted(picked)}}, ensure_ascii=False))


if __name__ == "__main__":
    main()
