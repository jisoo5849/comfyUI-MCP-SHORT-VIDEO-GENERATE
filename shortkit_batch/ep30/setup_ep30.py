"""12-21 StatUpAI 홍보 대본 보완본(Downloads\\scripts_metadata_내레이션보완.csv) EP.02~EP.30 → 키트 e02~e30.
- 자막 = 보완본 narration 글자 그대로, 화면 폭에 맞춰 두 줄(' / ')로 나눈다(user9/split_user9b.py 의 wrap 과 같은 폭 계산).
- 화풍 = EP.01(v13)과 같은 실사풍 3D image_style. concept 은 편 주제.
- 결과: ep30/subs.json, ep30/styles.json, ep30/order.json(생성 우선순위). 자막이 원문과 같은지 스스로 검사한다.
"""
import csv, json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = Path(r"C:/Users/shj04/Downloads/scripts_metadata_내레이션보완.csv")
V13 = Path(r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_user9_en/v13.json")
MAXW = 16.0

# 사용자 12-21: 영화 → 유명한 역사·문구 → 실험 → 나머지(대중적인 것 먼저)
ORDER = [5, 12,                      # 영화
         2, 3, 8, 13, 11, 15,        # 유명한 역사·문구
         4, 18,                      # 실험
         9, 10, 14, 17, 19, 7, 6, 16, 20,   # 일상 비유
         26, 27, 28, 24, 25, 29, 22, 21, 23,  # 기술 응용
         30]                         # 피날레
assert sorted(ORDER) == list(range(2, 31)), ORDER


def w(ch):
    if ch == " ": return 0.3
    if re.match(r"[가-힣ㄱ-ㅎㅏ-ㅣ一-龥“”‘’]", ch): return 1.0
    if ch in ",.?!'\"()·:;~-": return 0.35
    if ch.isupper(): return 0.65
    return 0.55


def width(s): return sum(w(c) for c in s)


def split2(t):
    """두 줄로 나눈다: 두 줄 모두 MAXW 이하, 길이 차이 최소, 쉼표 뒤·한 글자 낱말 앞 피하기."""
    words = t.split(" ")
    best = None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        if width(a) > MAXW or width(b) > MAXW:
            continue
        cost = abs(width(a) - width(b))
        if re.search(r"[,]$", words[k - 1]): cost -= 2.5
        if len(words[k - 1]) == 1: cost += 6
        if best is None or cost < best[0]:
            best = (cost, f"{a} / {b}")
    if best is None:
        raise SystemExit(f"두 줄에 안 들어감: {t}")
    return best[1]


rows = list(csv.DictReader(open(SRC, encoding="utf-8-sig", newline="")))
style = json.loads(V13.read_text(encoding="utf-8"))["image_style"]
subs, styles = {}, {}
for r in rows:
    n = int(r["episode_no"].split(".")[1])
    if n == 1:
        continue
    sid = f"e{n:02d}"
    if sid not in subs:
        subs[sid] = {"title": f"{r['episode_no']} {r['topic']}", "subs": []}
        styles[sid] = {"concept": f"{r['topic']} — {r['category']} / {r['pillar']}", "image_style": style}
    subs[sid]["subs"].append(split2(r["narration"]))

# 자기 검사: ' / ' 를 띄어쓰기로 되돌리면 보완본 narration 과 글자 하나까지 같아야 한다
for r in rows:
    n = int(r["episode_no"].split(".")[1])
    if n == 1:
        continue
    got = subs[f"e{n:02d}"]["subs"][int(r["cut_no"]) - 1].replace(" / ", " ")
    assert got == r["narration"], (r["episode_no"], r["cut_no"], got, r["narration"])
assert len(subs) == 29 and all(len(v["subs"]) == 10 for v in subs.values())

(HERE / "subs.json").write_text(json.dumps(subs, ensure_ascii=False, indent=1), encoding="utf-8")
(HERE / "styles.json").write_text(json.dumps(styles, ensure_ascii=False, indent=1), encoding="utf-8")
(HERE / "order.json").write_text(json.dumps([f"e{n:02d}" for n in ORDER]), encoding="utf-8")
widest = max((width(x), x) for v in subs.values() for s in v["subs"] for x in s.split(" / "))
print("편", len(subs), "| 가장 넓은 줄", round(widest[0], 2), widest[1])
print("e05 자막:", json.dumps(subs["e05"]["subs"], ensure_ascii=False))
