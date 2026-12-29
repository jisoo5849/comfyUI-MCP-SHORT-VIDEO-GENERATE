"""대본 v6 30편 기획(12-21 사용자 "팀원전달_대본v6에 있는 대본 … 그 폴더에 있는 대본으로 숏폼 제작해줘 처음부터 끝까지").

- 대사·덩어리·읽기 표: Downloads/팀원전달_대본v6/팀원전달_대본v6/기획틀/CEO_EPnn.json 의 subtitle·phrases·read_map 그대로.
- 장면·움직임: 같은 편의 이미 검사한 사람 없는 장면을 씀(컷별 visual_hint 가 보완본 CSV 와 300컷 모두 같음).
  - EP.02~30: 키트 output/plans_ep30_en/eNN.json, EP.01: plans_user9_en/v13.json(12-20 EP.01).
- 화풍: 팀원 자막 문서대로 주인공을 위쪽 1/3 에 두고 가운데·아래를 비움(자막 55% 높이) → v6 예시 EP.13 과 같은 image_style.
- EP.13 은 이미 v6 대본으로 만들었으므로(er13, 고른 목소리) 뺀다.
결과: 키트 output/plans_v6all/e6vNN.json, shortkit_batch/v6all/phrases.txt
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")
SRC = Path(r"C:\Users\shj04\Downloads\팀원전달_대본v6\팀원전달_대본v6\기획틀")
OUT = KIT / "output" / "plans_v6all"
OUT.mkdir(exist_ok=True)
sys.path.insert(0, str(HERE))
import tts_phrasing as tp  # noqa: E402

STYLE = json.loads((KIT / "output" / "plans_v6ex" / "e6v13.json").read_text(encoding="utf-8"))["image_style"]
SKIP = {13: "v6 대본으로 er13 을 만듦(12-21, 고른 목소리)"}
PERSON = re.compile(r"\b(person|people|man|woman|men|women|boy|girl|child|researcher|scientist|developer|engineer|analyst|"
                    r"hand|hands|finger|fingers|face|character|figure|silhouette)\b", re.I)


# EP.01 6컷(12-20 v13)은 뒷모습 개발자가 나옴 → 이 배치 규칙(사람 없음)대로 빈 의자로 바꿈
OVERRIDE = {(1, 6): {
    "scene": "A dim office late at night, lit only by a desk lamp. An empty office chair is pushed back from the desk, facing two "
             "large monitors in the upper middle filled with dense tangled abstract glowing symbols and wavy shapes that cannot be "
             "read. A cold cup of coffee sits on the desk. No numbers, letters, or labels anywhere.",
    "motion": "The camera remains locked off. Nothing enters the frame. The abstract shapes on the monitors flicker faintly and the "
              "desk lamp light stays steady, then everything holds still."}}


def norm(s):
    return re.sub(r"[\s/,.]", "", s)


errs, rep, ids = [], [], []
for n in range(1, 31):
    if n in SKIP:
        continue
    src = json.loads((SRC / f"CEO_EP{n:02d}.json").read_text(encoding="utf-8"))
    base = KIT / "output" / ("plans_user9_en/v13.json" if n == 1 else f"plans_ep30_en/e{n:02d}.json")
    old = json.loads(base.read_text(encoding="utf-8"))
    if len(old["cuts"]) != len(src["cuts"]):
        errs.append(f"EP.{n:02d} 컷 수 다름 {len(old['cuts'])} / {len(src['cuts'])}")
        continue
    rm = src.get("read_map") or {}
    cuts = []
    for i, (c, o) in enumerate(zip(src["cuts"], old["cuts"]), 1):
        shown = "".join(c["phrases"])
        for k, v in rm.items():
            shown = shown.replace(k, v)
        if norm(shown) != norm(c["subtitle"]):
            errs.append(f"EP.{n:02d} 컷 {i}: 덩어리(읽기 표 적용)와 읽는 대사가 다름")
        o = dict(o, **OVERRIDE.get((n, i), {}))
        for t in (o["scene"], o["motion"]):
            hit = PERSON.findall(re.sub(r"cat silhouettes?|silhouette of the same cat", "", t))
            if hit:
                errs.append(f"EP.{n:02d} 컷 {i}: 사람 낱말 {hit}")
        for ph in c["phrases"]:
            if tp.team_width(ph) > 12.5:
                errs.append(f"EP.{n:02d} 컷 {i}: 덩어리 폭 {tp.team_width(ph):.1f} ({ph})")
        cuts.append({"subtitle": c["subtitle"], "phrases": c["phrases"], "scene": o["scene"], "motion": o["motion"],
                     "visual_hint": c.get("visual_hint", "")})
        rep.append(f"EP.{n:02d} {i:2d} | " + " / ".join(c["phrases"]) + f"   (읽기: {c['subtitle']})")
    plan = {"title": f"EP.{n:02d} {src['title']}", "image_style": STYLE, "cuts": cuts,
            "_source": f"팀원전달_대본v6 기획틀/CEO_EP{n:02d}.json(대사·덩어리·읽기 표 그대로) + 장면·움직임 {base.relative_to(KIT / 'output').as_posix()}"}
    if rm:
        plan["read_map"] = rm
    (OUT / f"e6v{n:02d}.json").write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
    ids.append(n)

(HERE / "v6all" / "phrases.txt").write_text("\n".join(rep) + "\n", encoding="utf-8")
(HERE / "v6all" / "order.json").write_text(json.dumps(ids), encoding="utf-8")
for e in errs:
    print("오류:", e)
print(f"v6 기획 {len(ids)}편 → {OUT}, 오류 {len(errs)}, 뺀 편 {SKIP}")
sys.exit(1 if errs else 0)
