import json
K = r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output"
R = {
"처음엔 점이 흩어지지만 / 계속 보내면 줄무늬가 드러나요.": "처음엔 점이 흩어지지만 / 계속 보내면 줄무늬가 보여요.",
"점 하나로는 규칙을 모르지만 / 쌓이면 간섭무늬가 완성돼요.": "점 하나론 규칙을 모르지만 / 쌓이면 간섭무늬가 돼요.",
"양자 계산도 한 번 측정으로는 / 전체 확률을 알기 어려워요.": "양자 계산도 한 번 측정으론 / 전체 확률을 알기 어려워요.",
"여러 번 측정해 모으면 / 숨은 확률 분포가 드러나요.": "여러 번 재서 모으면 / 숨은 확률 분포가 보여요.",
"그 결과를 / SCI급 논문 원고에 담아내요.": "그 결과를 / SCI급 논문 원고에 담아요.",
}
p = "user3/subs.json"; s = json.load(open(p, encoding="utf-8"))
s["u05"]["subs"] = [R.get(x, x) for x in s["u05"]["subs"]]
assert sum(x in R.values() for x in s["u05"]["subs"]) == len(R), s["u05"]["subs"]
json.dump(s, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for d in ("plans_user3", "plans_user3_en"):
    f = f"{K}/{d}/u05.json"; j = json.load(open(f, encoding="utf-8"))
    for c in j["cuts"]: c["subtitle"] = R.get(c["subtitle"], c["subtitle"])
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=1))
print("ok")
