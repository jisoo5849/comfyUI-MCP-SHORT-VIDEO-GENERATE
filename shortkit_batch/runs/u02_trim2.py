import json
K = r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output"
m = {
"양자역학에서 말하는 / '중첩 상태'란": "양자역학의 / '중첩 상태'란",
"양자컴퓨터는 이런 큐비트로 / 여러 경우를 한번에 계산합니다": "양자컴퓨터는 이런 큐비트로 / 여러 경우를 한번에 계산해요",
"StatUpAi는 이런 양자컴퓨팅으로 / 고전컴퓨터보다": "StatUpAi는 양자컴퓨팅으로 / 고전컴퓨터보다",
"더 정확한 결과를 도출합니다.": "더 정확한 결과를 도출해요.",
}
p = "user3/subs.json"; s = json.load(open(p, encoding="utf-8"))
s["u02"]["subs"] = [m.get(x, x) for x in s["u02"]["subs"]]
assert sum(x in m.values() for x in s["u02"]["subs"]) == len(m), s["u02"]["subs"]
for d in ("plans_user3", "plans_user3_en"):
    f = f"{K}/{d}/u02.json"; j = json.load(open(f, encoding="utf-8"))
    for c in j["cuts"]: c["subtitle"] = m.get(c["subtitle"], c["subtitle"])
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=1))
json.dump(s, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")
