"""마감 시각에 숏폼 작업을 멈춘다(사용자 12-08: '숏폼 생성은 저녁 9:50분까지만, 이후엔 작업 멈춰줘').

  <sec_env python> -X utf8 stop_at.py --at "2026-12-08 21:50"

마감이 되면 차례로:
 1) 내 PC 진행기(gen_driver.py·cutlist_driver.py)와 컷 목록 만들기(to_cutlist.py)를 끝낸다.
    after_run.py 는 끝내지 않는다(생성이 이미 끝났으면 받기·끝 카드만 하고 스스로 끝남, 멈춘 작업이면 실패로 끝남).
 2) 허브 키트 작업공간(admin-shortkit, 중계 8190) 대기열: 기다리는 우리 작업을 지우고, 도는 작업은 멈춘다.
    이 작업공간 대기열에는 키트 작업만 있다. 다른 작업공간·남의 작업은 건드리지 않는다.
 3) 아직 화면에서 보내지 않은 shortkit/queue/*_api.json 은 _held 로 이름을 바꿔 화면 실행기가 보내지 않게 한다.
결과는 runs/stop_report.json.
"""
import argparse
import datetime as dt
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
RELAY = "http://127.0.0.1:8190"
NO_PROXY = urllib.request.build_opener(urllib.request.ProxyHandler({}))


def call(path, body=None, method=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(RELAY + path, data=data, method=method or ("POST" if data else "GET"),
                                 headers={"Content-Type": "application/json"} if data else {})
    with NO_PROXY.open(req, timeout=30) as r:
        t = r.read().decode("utf-8")
    try:
        return json.loads(t) if t else {}
    except ValueError:
        return t


def kill_local() -> list:
    ps = ("Get-CimInstance Win32_Process | Where-Object { $_.Name -eq 'python.exe' -and $_.CommandLine -match "
          "'gen_driver\\.py|cutlist_driver\\.py|to_cutlist\\.py' } | ForEach-Object { "
          "$c = $_.CommandLine; Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue; "
          "\"$($_.ProcessId) $($c.Substring(0, [Math]::Min(120, $c.Length)))\" }")
    r = subprocess.run(["powershell", "-NoProfile", "-Command", ps], capture_output=True, text=True, encoding="utf-8",
                       errors="replace")
    return [ln for ln in r.stdout.splitlines() if ln.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--at", required=True)
    a = ap.parse_args()
    at = dt.datetime.strptime(a.at, "%Y-%m-%d %H:%M")
    print(f"마감 {at} 까지 기다림", flush=True)
    while dt.datetime.now() < at:
        time.sleep(min(30, max(1, (at - dt.datetime.now()).total_seconds())))
    rep = {"at": time.strftime("%Y-%m-%d %H:%M:%S")}
    # 1) 내 PC 진행기 먼저(새 편이 올라가지 않게)
    rep["killed_local"] = kill_local()
    # 3) 보내지 않은 _api.json 보류
    held = []
    try:
        names = call("/api/userdata?dir=shortkit%252Fqueue")
        for n in names if isinstance(names, list) else []:
            if n.endswith("_api.json") and n[:-9] + "_submitted.json" not in names:
                src = f"shortkit%252Fqueue%252F{n}"
                dst = f"shortkit%252Fqueue%252F{n[:-9]}_held.json"
                call(f"/api/userdata/{src}/move/{dst}?overwrite=true", body={}, method="POST")
                held.append(n)
    except Exception as e:  # noqa: BLE001
        rep["held_error"] = str(e)
    rep["held"] = held
    # 2) 허브 키트 작업공간 대기열
    try:
        q = call("/queue")
        pend = [x[1] for x in q.get("queue_pending", [])]
        run = [x[1] for x in q.get("queue_running", [])]
        if pend:
            call("/queue", {"delete": pend})
        for pid in run:
            call("/interrupt", {"prompt_id": pid})
        rep["hub_deleted_pending"], rep["hub_interrupted"] = pend, run
        time.sleep(20)
        q2 = call("/queue")
        rep["hub_after"] = {"running": [x[1] for x in q2.get("queue_running", [])],
                            "pending": [x[1] for x in q2.get("queue_pending", [])]}
    except Exception as e:  # noqa: BLE001
        rep["hub_error"] = str(e)
    # 진행기가 다시 살아 있지 않은지 한 번 더
    rep["killed_local_2"] = kill_local()
    (HERE / "runs" / "stop_report.json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(rep, ensure_ascii=False), flush=True)


if __name__ == "__main__":
    main()
