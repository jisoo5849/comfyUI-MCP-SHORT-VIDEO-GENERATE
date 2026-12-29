"""12-20 사용자 원문 9편 기획 점검기.  python -X utf8 check_user9.py v01 [--mark]
오류: 자막이 subs.json 과 글자 하나라도 다름 / 컷 수 다름 / image_style 이 styles.json 과 다름 /
      영문 장면·움직임에 한글 / 장면 250~450자 밖 / 장면 끝이 END 가 아님 / 움직임 1~260자 밖 / 움직임에 'Nothing enters the frame' 없음
주의: 손·불꽃·화면 글자 위험 낱말.  --mark: 오류가 없으면 ready/vNN.ok 를 만든다."""
import json, re, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
EN = Path(r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_user9_en")
END = "No numbers, letters, or labels anywhere."
HANGUL = re.compile(r"[가-힣ㄱ-ㅎ]")
RISK = ["hand", "finger", "candle", "flame", "fire torch", "screen showing", "monitor showing", "sign", "poster", "book cover", "rod", "tube"]
sid = sys.argv[1]
subs = json.loads((HERE / "subs.json").read_text(encoding="utf-8"))[sid]
style = json.loads((HERE / "styles.json").read_text(encoding="utf-8"))[sid]["image_style"]
errs, warns = [], []
try:
    d = json.loads((EN / f"{sid}.json").read_text(encoding="utf-8"))
except Exception as e:
    print(f"[오류] {sid}: 파일을 못 읽음 {e}"); sys.exit(1)
if d.get("title") != subs["title"]: errs.append("제목이 원문과 다름")
if d.get("image_style") != style: errs.append("image_style 이 styles.json 과 다름")
cuts = d.get("cuts") or []
if len(cuts) != len(subs["subs"]): errs.append(f"컷 수 {len(cuts)} ≠ {len(subs['subs'])}")
for i, (c, s) in enumerate(zip(cuts, subs["subs"]), 1):
    if c.get("subtitle") != s: errs.append(f"컷 {i}: 자막이 원문과 다름")
    sc, mo = c.get("scene") or "", c.get("motion") or ""
    if HANGUL.search(sc + mo): errs.append(f"컷 {i}: 장면·움직임에 한글")
    if "Claymation" not in style and re.search(r"\bclay\b|plasticine", sc + " " + mo, re.I): errs.append(f"컷 {i}: 클레이 화풍이 아닌데 clay/plasticine 낱말")
    if not 250 <= len(sc) <= 450: errs.append(f"컷 {i}: 장면 {len(sc)}자(250~450)")
    if not sc.endswith(END): errs.append(f"컷 {i}: 장면 끝 문장이 END 가 아님")
    if not 1 <= len(mo) <= 260: errs.append(f"컷 {i}: 움직임 {len(mo)}자(1~260)")
    if "Nothing enters the frame" not in mo: errs.append(f"컷 {i}: 움직임에 'Nothing enters the frame' 없음")
    low = (sc + " " + mo).lower()
    r = [w for w in RISK if re.search(r"\b" + re.escape(w), low)]
    if r: warns.append(f"컷 {i}: 위험 낱말 {r}")
print(f"{sid} 컷 {len(cuts)} | 오류 {len(errs)} | 주의 {len(warns)}")
for e in errs: print("  [오류]", e)
for w in warns: print("  [주의]", w)
if not errs and "--mark" in sys.argv:
    (HERE / "ready").mkdir(exist_ok=True); (HERE / "ready" / f"{sid}.ok").write_text("ok", encoding="utf-8"); print("  준비 표시 남김")
sys.exit(1 if errs else 0)
