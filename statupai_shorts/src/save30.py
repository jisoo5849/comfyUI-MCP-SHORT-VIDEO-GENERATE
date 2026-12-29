# -*- coding: utf-8 -*-
import json, os, shutil, subprocess, sys
j = json.load(open("final_log.json", encoding="utf-8"))
wk = os.path.join(os.path.dirname(j["56"]["out"]), "_작업자료")
r = subprocess.run([sys.executable, "-X", "utf8", "make_plan_html.py", os.path.join(wk, "기획표_인문학_52-67.html")], capture_output=True, text=True)
print("plan", r.returncode, r.stdout.strip()[-200:], r.stderr[-300:])
for f in ("templates.py", "post.py", "vcompare.py", "vstrip.py", "shake.py", "same_check.py", "make_plan_html.py", "final_log.json"):
    shutil.copy2(f, os.path.join(wk, "scripts", f))
md = os.path.join(wk, "진행상황.md"); t = open(md, encoding="utf-8").read()
a = "- 판화(양피지) 그림용 자동 검사:"
assert t.count(a) == 1
note = ("- **길이 설계 변경 (2026-12-08, 사용자 요청)**: 앞으로 만드는 숏폼은 **약 30초**(718프레임, 29.9초), 끝 Elixir 카드는 **1초**(25프레임).\n"
        "  장면 1~5를 예전 비율 그대로 1.32배 → 6.0·5.4·5.4·5.4·6.7초 (templates.py 의 FRAMES_30 = 145·129·129·129·161·25).\n"
        "  Elixir 글자는 카드가 시작될 때 0.2초 만에 나타남(예전 3초 카드는 0.6초에 걸쳐 나타났음).\n"
        "  이미 완성된 25초판 11편은 그대로 두며, post.py·shake.py 등은 영상의 프레임 수를 보고 25초·30초 배치를 스스로 고름(다시 합성해도 25초판은 화면이 한 프레임도 다르지 않음을 확인).\n"
        "  끝 카드 영상이 이상하면 `post.py --still 6` 으로 끝 카드 그림(sf67_endM.png)을 천천히 확대하는 화면으로 바꿀 수 있음.\n")
t = t.replace(a, note + a)
open(md, "w", encoding="utf-8").write(t); print("md ok")
