import json
K = r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output"
R = {
"동전을 던지면 / 앞면이나 뒷면이 나옵니다": "동전을 던지면 / 앞면이나 뒷면이 나와요",
"원자가 붕괴하면 독가스 병이 / 깨지도록 연결되어 있습니다": "원자가 붕괴하면 독가스 병이 / 깨지게 연결돼 있어요",
"독가스가 나오면 고양이는 죽고 / 나오지않으면 살아 있습니다": "독가스가 나오면 고양이는 죽고 / 안 나오면 살아 있어요",
"살아 있는 상태와 죽은 상태가 / 중첩된 것처럼 표현됩니다": "산 상태와 죽은 상태가 / 중첩된 것처럼 표현돼요",
}
p = "user3/subs.json"; s = json.load(open(p, encoding="utf-8"))
s["u02"]["subs"] = [R.get(x, x) for x in s["u02"]["subs"]]
assert sum(x in R.values() for x in s["u02"]["subs"]) == len(R), s["u02"]["subs"]
json.dump(s, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for d in ("plans_user3", "plans_user3_en"):
    f = f"{K}/{d}/u02.json"; j = json.load(open(f, encoding="utf-8"))
    for c in j["cuts"]: c["subtitle"] = R.get(c["subtitle"], c["subtitle"])
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=1))
print("ok")
