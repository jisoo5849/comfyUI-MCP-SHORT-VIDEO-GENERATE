"""67편 생성 진행기: 컷 목록이 준비된 편부터 차례로 화면 실행에 넘기고, 끝나면 받아서 끝 카드·점검·사이클 기록까지.

  <sec_env python> -X utf8 gen_driver.py --ids 1-67

편마다:
 1) runs/cutlist_status.json 에서 sNN 컷 목록이 준비될 때까지 기다림(실패면 건너뛰고 기록)
 2) screen_prep.py --name sNN → 허브 userdata shortkit/queue/sNN_api.json (키트 --dry-run 검사 포함)
 3) 화면 실행기(page_runner.js, 허브 화면 안)가 보내고 남기는 shortkit/queue/sNN_submitted.json 을 기다림 → prompt_id
 4) after_run.py --id N --pid … → 받기·점검 1~4·끝 카드·cycle_log record
이미 runs/sNN.json 이 있으면 건너뛴다. 상태는 runs/gen_status.json.
"""
import argparse
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True
KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")
HERE = Path(__file__).resolve().parent
RELAY = "http://127.0.0.1:8190"
NO_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))
PY = sys.executable


def ud_path(rel: str) -> str:
    return rel.replace("/", "%252F")


def ud_get(rel: str):
    try:
        with NO_PROXY.open(f"{RELAY}/api/userdata/{ud_path(rel)}", timeout=30) as r:
            return json.loads(r.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def ud_delete(rel: str):
    req = urllib.request.Request(f"{RELAY}/api/userdata/{ud_path(rel)}", method="DELETE")
    try:
        NO_PROXY.open(req, timeout=30).read()
    except urllib.error.HTTPError as e:
        if e.code != 404:
            raise


def parse_ids(s: str) -> list:
    out = []
    for part in s.split(","):
        if "-" in part:
            a, b = part.split("-")
            out += list(range(int(a), int(b) + 1))
        elif part:
            out.append(int(part))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ids", required=True)
    ap.add_argument("--plans-dir", default=str(KIT / "output" / "plans"), help="준비·마무리·사이클 기록에 쓸 한국어 기획(구체 장면판은 output/plans_literal)")
    ap.add_argument("--prefix", default="s", help="편 이름 앞글자(67편 배치는 s, 12-11 30편 배치는 q)")
    ap.add_argument("--deliver", default="", help="완성본을 둘 폴더(비우면 after_run 기본값)")
    ap.add_argument("--cycle-offset", type=int, default=0, help="사이클 번호 = 편 번호 + 이 값(옛 기록을 덮어쓰지 않으려고 30편 배치는 100)")
    ap.add_argument("--workflow", default="", help="보낼 API 워크플로(비우면 screen_prep 기본값). 12-14 사용자 3편은 경량판")
    a = ap.parse_args()
    st_p = HERE / "runs" / "gen_status.json"
    st_p.parent.mkdir(exist_ok=True)
    status = json.loads(st_p.read_text(encoding="utf-8")) if st_p.exists() else {}

    def save(sid, **kw):
        status[sid] = dict(status.get(sid, {}), **kw, at=time.strftime("%Y-%m-%d %H:%M:%S"))
        st_p.write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")

    for i in parse_ids(a.ids):
        sid = f"{a.prefix}{i:02d}"
        if (HERE / "runs" / f"{sid}.json").exists():
            print(f"{sid} 건너뜀(이미 끝)", flush=True)
            continue
        cl_status = HERE / "runs" / "cutlist_status.json"
        while True:
            cs = json.loads(cl_status.read_text(encoding="utf-8")).get(sid) if cl_status.exists() else None
            if cs:
                break
            time.sleep(60)
        if not cs["ok"]:
            print(f"{sid} 컷 목록 실패 → 건너뜀", flush=True)
            save(sid, step="cutlist", ok=False)
            continue
        plan = Path(a.plans_dir) / f"{sid}.json"
        cutlist = KIT / "output" / "preprod" / sid / "cutlist.txt"
        ud_delete(f"shortkit/queue/{sid}_submitted.json")
        r = subprocess.run([PY, "-X", "utf8", str(HERE / "screen_prep.py"), "--name", sid, "--cutlist", str(cutlist),
                            "--plan", str(plan)] + (["--workflow", a.workflow] if a.workflow else []), capture_output=True, text=True, encoding="utf-8")
        print(r.stdout.strip().splitlines()[-1] if r.stdout.strip() else "", flush=True)
        if r.returncode != 0:
            print(f"{sid} 준비 실패: {r.stderr[-800:]}", flush=True)
            save(sid, step="prep", ok=False, err=r.stderr[-800:])
            continue
        save(sid, step="queued")
        t0 = time.time()
        sub = None
        while sub is None:
            sub = ud_get(f"shortkit/queue/{sid}_submitted.json")
            if sub is None:
                if time.time() - t0 > 6 * 3600:
                    break
                time.sleep(20)
        if not sub or not sub.get("prompt_id"):
            print(f"{sid} 화면 보내기 실패: {json.dumps(sub, ensure_ascii=False)[:800]}", flush=True)
            save(sid, step="submit", ok=False, err=sub)
            continue
        pid = sub["prompt_id"]
        print(f"{sid} 화면에서 보냄 prompt_id {pid} (대기열 번호 {sub.get('number')})", flush=True)
        save(sid, step="running", pid=pid)
        log = HERE / "runs" / f"{sid}_after.log"
        with open(log, "w", encoding="utf-8") as lf:
            rr = subprocess.run([PY, "-X", "utf8", str(HERE / "after_run.py"), "--id", str(i), "--pid", pid,
                                 "--plan", str(plan), "--cutlist", str(cutlist), "--prefix", a.prefix, "--cycle-offset", str(a.cycle_offset)]
                                + (["--deliver", a.deliver] if a.deliver else []), stdout=lf, stderr=subprocess.STDOUT)
        tail = log.read_text(encoding="utf-8").strip().splitlines()[-3:]
        print(f"{sid} 마무리 종료 코드 {rr.returncode}: {' / '.join(tail)}", flush=True)
        save(sid, step="done" if rr.returncode == 0 else "after_run", ok=rr.returncode == 0, pid=pid)
    print("끝. 실패:", [k for k, v in status.items() if v.get("ok") is False] or "없음", flush=True)


if __name__ == "__main__":
    main()
