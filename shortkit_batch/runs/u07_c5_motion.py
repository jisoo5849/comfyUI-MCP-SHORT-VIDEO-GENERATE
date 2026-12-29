import json
K = r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output"
new = {"plans_user3_en": "The camera remains locked off. A soft warm glow rises slowly along the rightmost bar from its base to its top, then everything holds still.",
       "plans_user3": "가장 오른쪽 막대를 따라 아래에서 위로 따뜻한 빛이 천천히 올라간 뒤 멈춤"}
for d, m in new.items():
    f = f"{K}/{d}/u07.json"; j = json.load(open(f, encoding="utf-8"))
    print(d, "이전:", j["cuts"][4]["motion"]); j["cuts"][4]["motion"] = m
    open(f, "w", encoding="utf-8").write(json.dumps(j, ensure_ascii=False, indent=1))
