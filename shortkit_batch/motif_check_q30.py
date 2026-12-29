"""영문 장면에서 공통 기호(StatUpAi 상자·양자 칩·큐비트) 묘사가 전체 구절로 들어갔는지 센다.
컷마다 그림을 따로 생성하므로, 기호가 나오는 컷마다 전체 구절이 있어야 한다.

  python -X utf8 motif_check.py            # 30편 모두
  python -X utf8 motif_check.py q05 q10    # 고른 편만
"""
import json
import re
import sys

EN = "C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_q30_en"
BOX_PARTS = ["rounded white clay analysis box", "glowing softly mint-green",
             "small transparent glass sphere holding a tiny golden arrow on its lid", "no logo or text on it"]
CHIP_PARTS = ["glowing square quantum chip", "atom ornament", "nucleus with orbit rings"]
QUBIT_PARTS = ["transparent glass", "golden arrow"]
# StatUpAi 상자가 아닌 상자(고양이 상자, 자개함)는 'the box' 로 걸리지 않게 뺀다
NOT_BRAND = {("q09", 1), ("q09", 2), ("q09", 3), ("q13", 1)}
argv = sys.argv[1:]
# 12-14 9비트판: --beats9 → plans_q30b_en, StatUpAi 상자는 컷 8·9 에만(컷 1~7 은 이야기, 서비스 이름이 아직 안 나옴)
BEATS9 = "--beats9" in argv
argv = [x for x in argv if x != "--beats9"]
if BEATS9:
    EN = "C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_q30b_en"
ids = argv or [f"q{i:02d}" for i in range(1, 31)]
probs = []
for qid in ids:
    p = json.load(open(f"{EN}/{qid}.json", encoding="utf-8"))
    for k, c in enumerate(p["cuts"], 1):
        low = c["scene"].lower()
        if BEATS9 and k <= 7 and "analysis box" in low:
            probs.append((qid, k, "StatUpAi 상자", ["컷 1~7 에 나옴(서비스 이름은 컷 8 부터)"]))
        brand_cut = (k >= 8) if BEATS9 else ((qid, k) not in NOT_BRAND)
        if brand_cut and re.search(r"analysis box|\bthe box\b|mint box|statupai", low):
            miss = [x for x in BOX_PARTS if x not in low]
            if miss:
                probs.append((qid, k, "StatUpAi 상자", miss))
        if "quantum chip" in low or re.search(r"\bchip\b", low):
            miss = [x for x in CHIP_PARTS if x not in low]
            if miss:
                probs.append((qid, k, "양자 칩", miss))
        if "qubit" in low:
            miss = [x for x in QUBIT_PARTS if x not in low]
            if miss:
                probs.append((qid, k, "큐비트", miss))
for qid, k, what, miss in probs:
    print(f"{qid} 컷{k} {what}: 빠진 구절 {miss}")
print("공통 기호 문제 컷", len(probs))
sys.exit(1 if probs else 0)
