import os, datetime
home = os.path.expanduser("~")
names = ["결측치_자동보정", "이상치_노이즈", "실시간_데이터_헬스체크", "발표용_시각화", "5개_분석파이프라인", "SCI급분석", "클릭몇번이면"]
roots = [os.path.join(home, x) for x in ("Downloads", "Desktop", "Videos", "Documents", "OneDrive", "Pictures")] + ["D:\\"]
seen = 0
for r in roots:
    if not os.path.isdir(r): continue
    for dp, dn, fn in os.walk(r):
        dn[:] = [x for x in dn if not x.startswith((".", "$", "node_modules", "AppData", "site-packages"))]
        for f in fn:
            if any(k in f for k in names):
                p = os.path.join(dp, f)
                print(p, os.path.getsize(p), datetime.datetime.fromtimestamp(os.path.getmtime(p)))
                seen += 1
print("found", seen)
