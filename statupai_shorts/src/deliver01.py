import json, shutil, os
j = json.load(open("final_log.json", encoding="utf-8"))
out = j["01"]["out"]; shutil.copy2("after/01.mp4", out); print(out, os.path.getsize(out))
wk = os.path.join(os.path.dirname(out), "_작업자료")
for k in range(1, 6):
    f = f"chosen/sf67_s01_k{k}.png"; d = os.path.join(wk, "scene_images", os.path.basename(f))
    if not os.path.exists(d): shutil.copy2(f, d); print("copied", d)
for f in ("final_log.json", "vjobs.json", "post.py"):
    shutil.copy2(f, os.path.join(wk, "scripts", f))
md = os.path.join(wk, "진행상황.md"); t = open(md, encoding="utf-8").read()
a = "| 01 | 3분만에_박사급_인사이트 | 장면 5/5 선택 |"
assert t.count(a) == 1
t = t.replace(a, "| 01 | 3분만에_박사급_인사이트 | 완성 (12-08, 30초판 첫 편) |")
b = "- 판화(양피지) 그림용 자동 검사:"
t = t.replace(b, "- 12-08 30초판 첫 편 01 완성: 장면이 길어지자(5.4~6.7초) LTX 가 다섯 장면 모두 그림을 바꿈(글자 깨짐·화살표 사라짐·막대 주저앉음) → 5장면 모두 정지 그림 확대, 끝 카드만 LTX. 흔들림 0.007px 이하.\n" + b)
open(md, "w", encoding="utf-8").write(t); print("md ok")
