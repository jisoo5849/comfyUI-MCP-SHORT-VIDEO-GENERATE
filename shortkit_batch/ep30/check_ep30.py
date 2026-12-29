"""12-21 StatUpAI 홍보 보완본 29편(e02~e30) 기획 점검기.  python -X utf8 check_ep30.py e05 [--mark]
user9/check_user9.py 를 바탕으로 경로만 바꾸고 아래를 더했다.
오류: 자막이 subs.json 과 글자 하나라도 다름 / 컷 수 다름 / image_style 이 styles.json 과 다름 / 한글판 없음·자막 다름 /
      영문 장면·움직임에 한글 / 장면 250~450자 밖 / 장면 끝이 END 가 아님 / 움직임 1~260자 밖 / 움직임에 'Nothing enters the frame' 없음 /
      사람·실존 인물·영화 캐릭터 낱말(초상권·저작권) / 제품 컷인데 정해진 분석 상자 문구 없음
주의: 손·불꽃·화면 글자 위험 낱말, 영상 모델이 붓기·가르기로 바꾸는 낱말, 동물.  --mark: 오류가 없으면 ready/eNN.ok 를 만든다."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
KIT = Path(r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
EN, KO = KIT / "plans_ep30_en", KIT / "plans_ep30"
END = "No numbers, letters, or labels anywhere."
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
HANGUL = re.compile(r"[가-힣ㄱ-ㅎ]")
RISK = ["hand", "finger", "candle", "flame", "fire", "smoke", "torch", "screen showing", "monitor showing", "sign", "poster",
        "book cover", "rod", "tube", "cylinder", "beam", "mirror", "pour", "liquid", "cup", "mug", "jar", "gap", "halves",
        "split open", "crack open", "keyboard", "keys"]
ANIMAL = ["cat", "dog", "owl", "bear", "fox", "rabbit", "bird", "mouse", "animal", "ant", "butterfly"]
# 사람·실존 인물·영화 캐릭터(낱말이 있으면 모델이 얼굴·복장을 그림)
PERSON = ["person", "people", "man", "men", "woman", "women", "human", "face", "scientist", "physicist", "mathematician",
          "driver", "courier", "researcher", "developer", "engineer", "doctor", "child", "silhouette of a",
          "einstein", "feynman", "turing", "laplace", "schrodinger", "schrödinger", "bohr", "heisenberg",
          "ant-man", "antman", "marvel", "superhero", "hero suit", "helmet", "costume", "actor", "character"]
sid = sys.argv[1]
subs = json.loads((HERE / "subs.json").read_text(encoding="utf-8"))[sid]
style = json.loads((HERE / "styles.json").read_text(encoding="utf-8"))[sid]["image_style"]
errs, warns = [], []
try:
    d = json.loads((EN / f"{sid}.json").read_text(encoding="utf-8"))
    k = json.loads((KO / f"{sid}.json").read_text(encoding="utf-8"))
except Exception as e:
    print(f"[오류] {sid}: 파일을 못 읽음 {e}"); sys.exit(1)
for name, p in (("영문", d), ("한글", k)):
    if p.get("title") != subs["title"]: errs.append(f"{name}판 제목이 원문과 다름")
    if p.get("image_style") != style: errs.append(f"{name}판 image_style 이 styles.json 과 다름")
    if [c.get("subtitle") for c in p.get("cuts") or []] != subs["subs"]: errs.append(f"{name}판 자막 목록이 subs.json 과 다름")
cuts = d.get("cuts") or []
if len(cuts) != len(subs["subs"]): errs.append(f"컷 수 {len(cuts)} ≠ {len(subs['subs'])}")
for i, (c, s) in enumerate(zip(cuts, subs["subs"]), 1):
    sc, mo = c.get("scene") or "", c.get("motion") or ""
    if HANGUL.search(sc + mo): errs.append(f"컷 {i}: 장면·움직임에 한글")
    if re.search(r"\bclay\b|plasticine", sc + " " + mo, re.I): errs.append(f"컷 {i}: 실사 화풍인데 clay/plasticine 낱말")
    if not 250 <= len(sc) <= 450: errs.append(f"컷 {i}: 장면 {len(sc)}자(250~450)")
    if not sc.endswith(END): errs.append(f"컷 {i}: 장면 끝 문장이 END 가 아님")
    if not 1 <= len(mo) <= 260: errs.append(f"컷 {i}: 움직임 {len(mo)}자(1~260)")
    if not mo.startswith("The camera remains locked off."): errs.append(f"컷 {i}: 움직임 첫 문장이 'The camera remains locked off.' 가 아님")
    if "Nothing enters the frame" not in mo: errs.append(f"컷 {i}: 움직임에 'Nothing enters the frame' 없음")
    if "StatUpAI" in s and BOX not in sc: errs.append(f"컷 {i}: 제품 컷인데 분석 상자 문구가 정확하지 않음")
    low = (sc + " " + mo).lower()
    p = [x for x in PERSON if re.search(r"\b" + re.escape(x) + r"\b", low)]
    if p: errs.append(f"컷 {i}: 사람·인물·캐릭터 낱말 {p}")
    r = [x for x in RISK if re.search(r"\b" + re.escape(x), low)]
    if r: warns.append(f"컷 {i}: 위험 낱말 {r}")
    a = [x for x in ANIMAL if re.search(r"\b" + re.escape(x) + r"s?\b", low)]
    if a: warns.append(f"컷 {i}: 동물 낱말 {a}")
print(f"{sid} 컷 {len(cuts)} | 오류 {len(errs)} | 주의 {len(warns)}")
for e in errs: print("  [오류]", e)
for w in warns: print("  [주의]", w)
if not errs and "--mark" in sys.argv:
    (HERE / "ready").mkdir(exist_ok=True); (HERE / "ready" / f"{sid}.ok").write_text("ok", encoding="utf-8"); print("  준비 표시 남김")
sys.exit(1 if errs else 0)
