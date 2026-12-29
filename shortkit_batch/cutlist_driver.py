"""컷 목록 만들기를 차례로 돌린다(키트 4~5단계, preprod/to_cutlist.py 그대로).

  <sec_env python> -X utf8 cutlist_driver.py --ids 1-67 [--wait-review]

- 편마다 키트 output/preprod/sNN/ 에 cutlist.txt·cutlist.json·tts/ 를 만들고, 로그는 output/preprod/sNN.log.
- 이미 cutlist.txt 가 기획 파일보다 새것이면 건너뛴다(다시 하려면 그 폴더를 지운다).
- --wait-review: 검토 파일(shortkit_batch/review/sNN.json)이 생길 때까지 기다린 뒤 시작(검토가 기획을 고칠 수 있어서).
- --no-llm --plans-dir <폴더>: 키트 ① 길(사용자 12-08 16:40 "기획,연출 단계 멈추고 그냥 실행해봐"). Claude 가 영문 scene·motion 을 쓴
  기획 사본(키트 output/plans_en/sNN.json)이 생기면 그것으로 LLM 없이 컷 목록을 만든다(대사 길이 재기는 그대로).
- 한 편이 실패해도 다음 편으로 넘어가고, 끝에 실패 목록을 보여 준다. 상태는 runs/cutlist_status.json.
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")
HERE = Path(__file__).resolve().parent
KIT_PY = r"C:\Python314\python.exe"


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
    ap.add_argument("--wait-review", action="store_true")
    ap.add_argument("--plans-dir", default=str(KIT / "output" / "plans"))
    ap.add_argument("--no-llm", action="store_true")
    ap.add_argument("--prefix", default="s", help="편 이름 앞글자(67편 배치는 s, 12-11 30편 배치는 q)")
    a = ap.parse_args()
    status_p = HERE / "runs" / "cutlist_status.json"
    status_p.parent.mkdir(exist_ok=True)
    status = json.loads(status_p.read_text(encoding="utf-8")) if status_p.exists() else {}
    for i in parse_ids(a.ids):
        sid = f"{a.prefix}{i:02d}"
        plan = Path(a.plans_dir) / f"{sid}.json"
        out = KIT / "output" / "preprod" / sid
        cl = out / "cutlist.txt"
        if cl.exists() and plan.exists() and cl.stat().st_mtime > plan.stat().st_mtime:
            print(f"{sid} 건너뜀(이미 있음)", flush=True)
            continue
        while a.no_llm and not plan.exists():
            time.sleep(20)
        if a.wait_review:
            while not (HERE / "review" / f"{sid}.json").exists():
                time.sleep(30)
        t0 = time.time()
        log = KIT / "output" / "preprod" / f"{sid}.log"
        with open(log, "w", encoding="utf-8") as lf:
            r = subprocess.run([KIT_PY, "-X", "utf8", str(KIT / "preprod" / "to_cutlist.py"), str(plan), "--out", str(out)] + (["--no-llm"] if a.no_llm else []),
                               stdout=lf, stderr=subprocess.STDOUT, cwd=str(KIT))
        sec = round(time.time() - t0, 1)
        ok = r.returncode == 0 and cl.exists()
        status[sid] = {"ok": ok, "code": r.returncode, "sec": sec, "at": time.strftime("%Y-%m-%d %H:%M:%S")}
        status_p.write_text(json.dumps(status, ensure_ascii=False, indent=1), encoding="utf-8")
        print(f"{sid} {'끝' if ok else '실패'} 코드 {r.returncode} {sec}초", flush=True)
    bad = [k for k, v in status.items() if not v["ok"]]
    print("실패:", bad or "없음")


if __name__ == "__main__":
    main()
