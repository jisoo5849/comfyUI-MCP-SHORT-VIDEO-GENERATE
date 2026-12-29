"""시험 한 건: 화면 실행기가 <name>_submitted.json 을 남길 때까지 기다렸다가 after_run.py --test 로 결과를 받는다.

  <sec_env python> -X utf8 test_wait.py --name a_ltx1 --id 2 --plan <기획.json> --cutlist <cutlist.txt> --title <제목>
"""
import argparse
import json
import subprocess
import sys
import time
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from gen_driver import ud_get  # noqa: E402


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--name", required=True)
    ap.add_argument("--id", required=True)
    ap.add_argument("--plan", required=True)
    ap.add_argument("--cutlist", required=True)
    ap.add_argument("--title", default=None)
    ap.add_argument("--real", action="store_true", help="시험이 아닌 정식 편(사이클 기록·키트_67편 폴더). 멈춘 편을 다시 만들 때")
    a = ap.parse_args()
    t0 = time.time()
    while True:
        sub = ud_get(f"shortkit/queue/{a.name}_submitted.json")
        if sub:
            break
        if time.time() - t0 > 3 * 3600:
            sys.exit("3시간 동안 제출되지 않음")
        time.sleep(20)
    print("제출됨", json.dumps(sub, ensure_ascii=False), flush=True)
    if not sub.get("prompt_id"):
        sys.exit("제출 오류")
    cmd = [sys.executable, "-X", "utf8", str(HERE / "after_run.py"), "--id", a.id, "--pid", sub["prompt_id"],
           "--plan", a.plan, "--cutlist", a.cutlist]
    if a.title:
        cmd += ["--title", a.title]
    if not a.real:
        cmd += ["--test"]
    r = subprocess.run(cmd)
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
