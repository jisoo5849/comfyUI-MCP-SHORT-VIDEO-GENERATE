"""화면에서 올린 키트 생성 한 건이 끝나기를 기다렸다가 마무리한다 (67편 배치용, 키트 밖 도구).

  <sec_env python> -X utf8 after_run.py --id N --pid <prompt_id> --plan <기획.json> --cutlist <cutlist.txt>
        [--title <완성 파일 이름에 쓸 제목>] [--test] [--timeout 10800]

하는 일:
1. 중계(키트 config 의 comfyui_url)로 /history/<pid> 를 보며 끝나기를 기다린다(남의 작업은 건드리지 않음).
2. 성공하면 키트 run_workflow.py 의 fetch_results 로 결과(mp4·목소리만·배경음만)를 키트 output/<이름표>/results/ 에 받는다.
3. 점검(START_HERE 7단계 1~4): 실제 길이 30~40초, 소리 줄기, 컷 수 = 기획 컷 수, 금지 표현 0건. 5번(StatUpAi 발음)은 사람이 듣는다.
4. endcard.py 로 끝 Elixir 카드 2초를 붙여 완성본을 Downloads\\숏폼\\키트_67편\\NN_제목.mp4 에 둔다(--test 면 _시험 폴더).
5. --test 가 아니면 키트 cycle_log.py record 로 사이클 기록을 남긴다(사이클 번호 = 편 번호).
결과 요약은 shortkit_batch/runs/sNN.json 에도 남긴다.
종료 코드: 0 성공 / 1 실행 실패·입력 문제 / 2 시간 초과(대기열에는 남아 있음)
"""
import argparse
import importlib.util
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from pathlib import Path

KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")
HERE = Path(__file__).resolve().parent
FFDIR = r"C:\Users\shj04\AppData\Local\Microsoft\WinGet\Packages\Gyan.FFmpeg_Microsoft.Winget.Source_8wekyb3d8bbwe\ffmpeg-9.1-full_build\bin"
KIT_PY = r"C:\Python314\python.exe"   # 키트 도구는 키트가 쓰는 python(3.14)으로
DELIVER = Path(r"C:\Users\shj04\Downloads\숏폼\키트_67편")
LINE = re.compile(r"^\s*(\d+)\s*\|([^|]*)\|([^|]*)\|([^|]*)\|\s*([0-9.]+)\s*$")
NO_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def kit_module(name: str, rel: str):
    spec = importlib.util.spec_from_file_location(name, KIT / rel)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def get(url: str, timeout=30):
    with NO_PROXY.open(urllib.request.Request(url, headers={"Accept": "application/json"}), timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8") or "{}")


def probe(path: Path) -> dict:
    out = subprocess.run([os.path.join(FFDIR, "ffprobe.exe"), "-v", "error", "-print_format", "json", "-show_format",
                          "-show_streams", str(path)], capture_output=True, text=True, encoding="utf-8").stdout
    try:
        d = json.loads(out)
    except Exception:  # noqa: BLE001
        return {}
    return {"sec": round(float(d["format"]["duration"]), 2),
            "audio": sum(1 for s in d["streams"] if s["codec_type"] == "audio"),
            "video": sum(1 for s in d["streams"] if s["codec_type"] == "video")}


def safe_name(s: str) -> str:
    s = re.sub(r'[\\/:*?"<>|]', "", s).strip()
    return re.sub(r"\s+", "_", s)[:60]


def forbidden_words() -> list[str]:
    t = (KIT / "rules" / "message_rules.md").read_text(encoding="utf-8")
    m = re.search(r"```forbidden\n(.*?)```", t, re.S)
    return [w.strip() for w in (m.group(1) if m else "").splitlines() if w.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", type=int, required=True)
    ap.add_argument("--pid", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--cutlist", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--test", action="store_true")
    ap.add_argument("--timeout", type=float, default=10800)
    ap.add_argument("--note", action="append", default=[])
    ap.add_argument("--prefix", default="s", help="runs/ 요약 파일 이름 앞글자")
    ap.add_argument("--deliver", default="", help="완성본 폴더(기본: Downloads\\숏폼\\키트_67편)")
    ap.add_argument("--cycle-offset", type=int, default=0, help="사이클 번호 = --id + 이 값")
    a = ap.parse_args()

    rw = kit_module("kit_run_workflow", "tools/run_workflow.py")
    p = rw.settings()
    url, tag = (p.get("comfyui_url") or "").rstrip("/"), p["_user_tag"]
    t0 = time.time()
    last = 0.0
    h = None
    while time.time() - t0 < a.timeout:
        try:
            h = get(f"{url}/history/{a.pid}").get(a.pid)
        except Exception:  # noqa: BLE001
            h = None
        if h and ((h.get("status") or {}).get("completed") or (h.get("status") or {}).get("status_str") == "error"):
            break
        if time.time() - last > 300:
            last = time.time()
            print(f"기다리는 중 {round((time.time() - t0) / 60)}분째 (prompt_id {a.pid})", flush=True)
        time.sleep(15)
    else:
        print(f"시간 초과({a.timeout:g}초): 대기열에는 남아 있음. prompt_id {a.pid}", flush=True)
        return 2
    gen_sec = round(time.time() - t0)
    st = (h.get("status") or {}).get("status_str", "")
    msgs = (h.get("status") or {}).get("messages", [])
    ts = [m[1].get("timestamp") for m in msgs if isinstance(m, list) and len(m) > 1 and isinstance(m[1], dict)]
    run_sec = round((max(ts) - min(ts)) / 1000) if len(ts) >= 2 else None
    print(f"끝: {st}, 기다림 포함 {gen_sec}초, 실행 {run_sec}초", flush=True)
    if st != "success":
        err = [m for m in msgs if m and m[0] == "execution_error"]
        print("실행 실패: " + json.dumps(err, ensure_ascii=False)[:1500], flush=True)
        return 1
    got = rw.fetch_results(url, "", h.get("outputs"), KIT / "output" / tag / "results")
    files = {}
    for rel, local, err in got:
        if not local:
            print(f"내려받기 실패 {rel}: {err}", flush=True)
            continue
        name = Path(local).name
        kind = "voice" if "_voice_" in name else "bgm" if "_bgm_" in name else "mp4" if name.endswith(".mp4") else "other"
        files[kind] = Path(local)
        print(f"내려받음: {Path(local).relative_to(KIT).as_posix()}", flush=True)
    if "mp4" not in files:
        print("mp4 를 받지 못함", flush=True)
        return 1

    # 7단계 점검 1~4
    plan = json.loads(Path(a.plan).read_text(encoding="utf-8"))
    cut_text = Path(a.cutlist).read_text(encoding="utf-8")
    cut_lines = [ln for ln in cut_text.splitlines() if LINE.match(ln)]
    pr = probe(files["mp4"])
    fw = forbidden_words()
    subs = " ".join(c.get("subtitle", "") for c in plan.get("cuts", [])[: len(cut_lines)])
    hits = [w for w in fw if w in subs]
    n_plan = len(plan.get("cuts", [])) if not a.test else len(cut_lines)
    checks = {
        # 12-14 사용자 원문(u)·12-17 어린이 15편(k)은 끝 카드 2초를 더해 40~50초 → 키트 결과는 38~48초
        "총 길이": {"sec": pr.get("sec"), "ok": ((38 if a.prefix in ("u", "k", "j") else 30) <= (pr.get("sec") or 0)
                                               <= (48 if a.prefix in ("u", "k", "j") else 40)) if not a.test else None},
        "소리": {"audio_streams": pr.get("audio"), "ok": (pr.get("audio") or 0) >= 1},
        "컷 수": {"cutlist": len(cut_lines), "plan": n_plan, "ok": len(cut_lines) == n_plan},
        "금지 표현": {"hits": hits, "ok": not hits},
        "StatUpAi 발음": {"ok": None, "note": "사람 확인 필요(목소리만 flac 의 마지막 컷)" if "StatUpAi" in subs else "해당 없음"},
    }
    print("점검: " + json.dumps(checks, ensure_ascii=False), flush=True)

    # 끝 카드
    title = a.title or plan.get("title") or f"{a.prefix}{a.id:02d}"
    deliver = Path(a.deliver) if a.deliver else DELIVER
    dest_dir = deliver / "_시험" if a.test else deliver
    final = dest_dir / f"{a.id:02d}_{safe_name(title)}.mp4"
    cmd = [sys.executable, "-X", "utf8", str(HERE / "endcard.py"), "--mp4", str(files["mp4"]), "--id", str(a.id),
           "--out", str(final)] + (["--bgm", str(files["bgm"])] if "bgm" in files else [])
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    if r.returncode != 0:
        print("끝 카드 실패: " + (r.stderr or r.stdout)[-1500:], flush=True)
        return 1
    card = json.loads(r.stdout.strip().splitlines()[-1])
    print(f"완성본: {final}  ({card})", flush=True)

    rec = None
    if not a.test:
        notes = ["끝 Elixir 카드 2초를 키트 결과 뒤에 내 PC ffmpeg 로 붙임(사용자 12-08 '매 편마다 끝 Elixir 카드를 붙혀', '마지막 Elixir 문구 2초로'), 완성본 " + final.as_posix(),   # 역슬래시는 cycle_log 다시 기록(re.sub) 때 오류 → / 로
                 ("GPU 승인 생략(사용자 12-08 'GPU 승인 없이 해 마음껏 사용해도 돼')" if a.prefix == "s" else
                  "GPU 사용은 실행 전에 사용자에게 따로 물어 승인받음(12-14 '3편 모두 진행', 경량판)" if a.prefix == "u" else
                  "GPU 사용은 사용자 요청으로 승인(12-17 '15개를 생성해줘'), 원래 판(사용자 12-17 '경량판 사용하지마')" if a.prefix == "k" else
                  "GPU 사용은 사용자 요청으로 승인(12-18 '새로 생성해줘'), 경량판(사용자 12-18 '경량화 사용해줘')" if a.prefix == "j" else
                  "GPU 사용은 이 배치(30편)의 기획 승인(사용자 12-11 '이대로 진행')과 별개로 실행 전에 사용자에게 따로 확인함(START_HERE 규칙)"),
                 "화면(192.168.10.29:8104 키트 작업공간)에서 실행, 화면 client_id",
                 ("자막은 사용자 원문(12-14) 글자 그대로 컷으로 나눔, 장면·움직임 영문은 Claude 가 씀(--no-llm)" if a.prefix == "u" else
                  "자막·장면·움직임은 Claude 가 씀(사용자 12-17 요청: 8세 눈높이, 주제→내용→StatUpAi 장점→마케팅 문구→Elixir 2초, 스토리 2/3 이상), --no-llm" if a.prefix == "k" else
                  "자막·장면·움직임은 Claude 가 씀(사용자 12-18: 추상적 말 대신 직관적 설명, 큐비트 등 진짜 이름과 풀이 + 12-17 틀 그대로), --no-llm" if a.prefix == "j" else
                  "구체 장면(사용자 12-08 '화풍만 클레이, 내용만 봐도 알 수 있게'): 장면·움직임 영문은 Claude 가 직접 씀, 노트북 LLM 연출 없이 --no-llm(사용자 '기획연출 없이')")] + a.note
        cmd = [KIT_PY, "-X", "utf8", str(KIT / "tools" / "cycle_log.py"), "record", "--cycle", str(a.id + a.cycle_offset),
               "--plan", str(a.plan), "--cutlist", str(a.cutlist), "--result", str(files["mp4"]), "--result", str(final)]
        for n in notes:
            cmd += ["--note", n.replace("\\", "/")]
        env = dict(os.environ, PATH=FFDIR + os.pathsep + os.environ.get("PATH", ""))
        rr = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", cwd=str(KIT), env=env)
        rec = {"code": rr.returncode, "out": (rr.stdout or "")[-800:], "err": (rr.stderr or "")[-800:]}
        print(f"사이클 기록: 종료 코드 {rr.returncode}", flush=True)

    out = {"id": a.id, "pid": a.pid, "status": st, "wait_sec": gen_sec, "run_sec": run_sec,
           "files": {k: str(v) for k, v in files.items()}, "checks": checks, "final": str(final), "card": card,
           "record": rec, "test": a.test}
    runs = HERE / "runs"
    runs.mkdir(exist_ok=True)
    (runs / (f"{a.prefix}{a.id:02d}{'_test' if a.test else ''}.json")).write_text(json.dumps(out, ensure_ascii=False, indent=1),
                                                                         encoding="utf-8")
    ok = all(v["ok"] is not False for v in checks.values())
    print("마무리 끝" + ("" if ok else " (점검 실패 항목 있음)"), flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main())
