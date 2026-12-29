"""보완본 남은 편 기획 v2 (12-21): 팀원전달 자막 덩어리 + 띄어읽기용 읽는 대사.
사용자 12-21: "ep.8번은 이상없어 자막 위치만 팀원전달 내용에 맞게 수정", "앞으로 생성 될 숏폼에도 소리 읽기 어색함 오류가 없도록".

  <whisper venv python> -X utf8 ep30/make_v2_plans.py

- 바탕: 키트 output/plans_ep30_en/eNN.json(장면·움직임·자막 그대로). 결과: output/plans_ep30_v2/eNN.json
- phrases(화면 덩어리): tts_phrasing.phrases_for — 폭 11 이하, 뜻 마디(쉼표·물음표 뒤 먼저)에서 나눔, 꾸미는 말과 꾸밈받는 말은 안 뗌,
  컷 끝 마침표는 화면에 안 씀. 팀원 문서 Downloads/팀원전달_대본v6/팀원전달_자막/자막_방식_정리.md 와 같은 규칙.
- subtitle(목소리가 읽는 대사): 가운뎃점 '·' 만 ', ' 로(목록으로 읽게). 화면 덩어리는 '·' 그대로 두고 read_map {"·": ", "} 으로 맞춤.
  그 밖의 글은 한 자도 안 바꿈. 어색한 끊김은 생성 전에 tts_pick.py 가 컷별 목소리 후보 가운데 골라 막는다.
- 대상: ep30/order.json 순서 가운데 아직 안 만든 편(runs/eNN.json 없음). EP.13 은 대본 v6 방식 예시(er13)로 만들었으므로 뺀다.
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import tts_phrasing as tp  # noqa: E402

K = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1\output")
SRC, OUT = K / "plans_ep30_en", K / "plans_ep30_v2"
SKIP = {"e13": "대본 v6 방식 예시 er13 으로 만듦(12-21)"}
OUT.mkdir(exist_ok=True)


def norm(s):  # burn_subs.py 검사와 같음(마침표 무시 포함)
    return re.sub(r"[\s/,.]", "", s)


order = json.loads((HERE / "ep30" / "order.json").read_text(encoding="utf-8"))
todo = [i for i in order if not (HERE / "runs" / f"{i}.json").exists() and i not in SKIP]
errs, warns, report = [], [], []
for sid in todo:
    p = json.loads((SRC / f"{sid}.json").read_text(encoding="utf-8"))
    rm = {}
    for n, c in enumerate(p["cuts"], 1):
        shown = c["subtitle"]
        c["phrases"] = tp.phrases_for(shown)
        if "·" in shown:
            c["subtitle_shown"] = shown
            c["subtitle"] = re.sub(r"\s*·\s*", ", ", shown)
            rm["·"] = ", "
        read_form = "".join(c["phrases"])
        for k, v in rm.items():
            read_form = read_form.replace(k, v)
        if norm(read_form) != norm(c["subtitle"]):
            errs.append(f"{sid} 컷 {n}: 덩어리와 읽는 대사가 다름")
        for ph in c["phrases"]:   # 문서: 폭 11 이하, 넘치면 burn_subs 가 11.9 넘는 덩어리만 글자를 줄임 → 꾸밈말을 떼야 할 때만 12.5 까지
            w = tp.team_width(ph)
            if w > 12.5:
                errs.append(f"{sid} 컷 {n}: 덩어리 폭 {w:.1f} > 12.5 ({ph})")
            elif w > 11:
                warns.append(f"{sid} 컷 {n}: 덩어리 폭 {w:.1f}(11 넘음{', 글자 조금 줄어듦' if w > 11.9 else ''}) {ph}")
        bad = [why for (g, why), w in zip(tp.classify(shown.replace(" / ", " ")), shown.replace(" / ", " ").split())
               if g == "B" and why.startswith(tp.STRONG)]
        report.append(f"{sid} {n:2d} | " + "  /  ".join(c["phrases"]) + (f"   (읽기: {c['subtitle']})" if "subtitle_shown" in c else ""))
    if rm:
        p["read_map"] = rm
    p["_source"] = "plans_ep30_en 그대로 + 팀원전달 자막 덩어리(phrases), '·' 는 읽을 때만 ', ' (12-21 v2)"
    (OUT / f"{sid}.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")

(HERE / "ep30" / "v2_phrases.txt").write_text("\n".join(report) + "\n", encoding="utf-8")
(HERE / "ep30" / "order_v2.json").write_text(json.dumps(todo, ensure_ascii=False), encoding="utf-8")
for e in errs:
    print("오류:", e)
for w in warns:
    print("알림:", w)
print(f"v2 기획 {len(todo)}편 → {OUT} | 덩어리 표 ep30/v2_phrases.txt | 순서 ep30/order_v2.json | 오류 {len(errs)}")
print("뺀 편:", SKIP)
sys.exit(1 if errs else 0)
