import json
K = r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output"
R = {"u05": {
"데이터와 연구 설계를 살펴 / 맞는 통계 검정을 고르고,": "데이터와 연구 설계에 맞는 / 통계 검정을 고르고,",
"경로를 측정하지 않으면 / 두 경로가 서로 간섭해요.": "경로를 재지 않으면 / 두 경로가 서로 간섭해요.",
}, "u07": {
"바둑판처럼 펼쳐진 맨해튼 / 목적지까지 어떤 길이 좋을까요?": "바둑판 같은 맨해튼 / 어떤 길로 가야 할까요?",
"동서남북으로 뻗은 도로마다 / 갈림길과 교차로가 이어져요": "도로마다 / 갈림길과 교차로가 이어져요",
"가장 짧은 길이 늘 좋을까요? / 신호등과 차량 흐름도 봐야 해요": "가장 짧은 길이 늘 좋을까요? / 신호와 차량 흐름도 봐야 해요",
"여러 차량의 이동까지 생각하면 / 최적의 경로는 더 복잡해지죠": "여러 차량까지 생각하면 / 최적 경로는 더 복잡해지죠",
}}
p = "user3/subs.json"; s = json.load(open(p, encoding="utf-8"))
for u, m in R.items():
    s[u]["subs"] = [m.get(x, x) for x in s[u]["subs"]]
    assert sum(x in m.values() for x in s[u]["subs"]) == len(m), (u, s[u]["subs"])
    for d in ("plans_user3", "plans_user3_en"):
        f = f"{K}/{d}/{u}.json"; j = json.load(open(f, encoding="utf-8"))
        for c in j["cuts"]: c["subtitle"] = m.get(c["subtitle"], c["subtitle"])
        open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=1))
json.dump(s, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
