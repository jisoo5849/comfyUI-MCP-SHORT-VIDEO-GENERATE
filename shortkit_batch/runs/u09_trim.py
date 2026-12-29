import json
K = r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output"
m = {"양자 최적화는 이 수식으로 / 더 나은 조합을 찾아요": "양자 최적화로 / 더 나은 조합을 찾아요",
     "AML은 변수 선택·모델 비교를 돕고 / 양자 머신러닝도 지원해요": "AML은 변수 선택·모델 비교와 / 양자 머신러닝을 도와요"}
p = "user3/subs.json"; s = json.load(open(p, encoding="utf-8"))
s["u09"]["subs"] = [m.get(x, x) for x in s["u09"]["subs"]]
assert sum(x in m.values() for x in s["u09"]["subs"]) == 2
for d in ("plans_user3", "plans_user3_en"):
    f = f"{K}/{d}/u09.json"; j = json.load(open(f, encoding="utf-8"))
    n = 0
    for c in j["cuts"]:
        if c["subtitle"] in m: c["subtitle"] = m[c["subtitle"]]; n += 1
    assert n == 2, (d, n)
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=1))
json.dump(s, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
