"""12-21 다시 만들기 두 편의 기획 만들기.
사용자: "ep.8번은 이상없어 자막 위치만 팀원전달 내용에 맞게 수정", "13번이 말할 때 이상하게 읽는 부분이 있어 … 13번 수정".
- er08: 보완본 e08 기획 그대로(읽는 대사·장면·움직임 한 자도 안 바꿈 → 같은 시드면 같은 목소리·같은 그림)
        + 팀원전달 자막 덩어리(phrases, tts_phrasing.phrases_for: 폭 11 이하·뜻 마디에서 나눔·컷 끝 마침표 안 씀).
- er13: v6 예시 e6v13 기획 그대로 + 어색하게 끊던 컷의 읽는 대사(subtitle)에만 쉼표를 뜻 마디에 넣음.
        화면 덩어리(phrases)는 그대로(자막 입히기 검사는 쉼표를 무시하므로 맞음). 컷별 목소리는 tts_pick.py 가 고름.
결과: 키트 output/plans_redo/er08.json, er13.json (길이 재기·생성·마무리·자막 입히기가 같은 파일을 씀)
"""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import tts_phrasing as tp  # noqa: E402

K = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1\output")
OUT = K / "plans_redo"
OUT.mkdir(exist_ok=True)


def norm(s):  # burn_subs.py 검사와 같음(+ 컷 끝 마침표는 화면에 안 쓰므로 무시)
    return re.sub(r"[\s/,.]", "", s)


errs = []
# ── er08 ──
p = json.loads((K / "plans_ep30_en" / "e08.json").read_text(encoding="utf-8"))
for i, c in enumerate(p["cuts"], 1):
    c["phrases"] = tp.phrases_for(c["subtitle"])
    if norm("".join(c["phrases"])) != norm(c["subtitle"]):
        errs.append(f"er08 컷 {i} 덩어리와 대사가 다름")
    for ph in c["phrases"]:
        if tp.team_width(ph) > 11:
            errs.append(f"er08 컷 {i} 폭 {tp.team_width(ph):.1f}: {ph}")
p["_source"] = "plans_ep30_en/e08.json 그대로 + phrases(팀원전달 자막 덩어리, 12-21)"
(OUT / "er08.json").write_text(json.dumps(p, ensure_ascii=False, indent=1), encoding="utf-8")

# ── er13 ──
COMMA = {4: "금융과 보안의 이상 거래도, 교묘한 암호와 같죠",
         5: "그래서, 기존 AI가 놓치는 이상 징후도, 양자로 잡아냅니다",
         9: "그 결과, 탐지 정확도를 높여, 보안과 금융 연구를 앞당깁니다"}
q = json.loads((K / "plans_v6ex" / "e6v13.json").read_text(encoding="utf-8"))
for n, new in COMMA.items():
    c = q["cuts"][n - 1]
    if norm(new) != norm(c["subtitle"]):
        errs.append(f"er13 컷 {n}: 쉼표 말고 글이 바뀜")
    c["subtitle_before"] = c["subtitle"]
    c["subtitle"] = new
q["_source"] = q.get("_source", "") + " | 12-21 er13: 컷 4·5·9 읽는 대사에 쉼표(뜻 마디), 목소리는 tts_pick 으로 고름"
(OUT / "er13.json").write_text(json.dumps(q, ensure_ascii=False, indent=1), encoding="utf-8")

for e in errs:
    print("오류:", e)
for sid, pl in (("er08", p), ("er13", q)):
    print(f"== {sid} {pl['title']}")
    for i, c in enumerate(pl["cuts"], 1):
        print(f"  {i:2d} " + "  |  ".join(f"{x}({tp.team_width(x):.1f})" for x in c["phrases"]))
sys.exit(1 if errs else 0)
