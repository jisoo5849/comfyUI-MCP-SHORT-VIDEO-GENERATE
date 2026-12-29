"""사용자 원문 자막 3편(12-14) 기획 점검기.

  python check_user3.py            # 세 편 모두
  python check_user3.py u02        # 한 편만

- 자막은 user3/subs.json 과 글자 하나까지 같아야 한다(오류).
- 영문 장면·움직임에 한글이 있으면 오류, 길이(영문 장면 250~450자·움직임 260자 이하, 한글 장면 130자·움직임 80자 이하) 밖이면 오류.
- 영문 장면 끝에 "No numbers, letters, or labels anywhere." 가 없으면 오류.
- StatUpAi 상자는 BOX_CUTS 의 컷에서만, 공통 문구 전체로(오류).
- 한글 장면에 사람 낱말이 있으면 주의.
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import plan_check as pc  # noqa: E402

KIT = Path(r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
KO, EN = KIT / "plans_user3", KIT / "plans_user3_en"
SUBS = json.loads((HERE / "subs.json").read_text(encoding="utf-8"))
BOX = ("a rounded white clay analysis box glowing softly mint-green, with a small transparent glass sphere "
       "holding a tiny golden arrow on its lid, no logo or text on it")
END = "No numbers, letters, or labels anywhere."
HANGUL = re.compile(r"[가-힣ㄱ-ㅎ]")


def check(uid: str) -> int:
    meta = SUBS[uid]
    errs, warns = [], []
    try:
        ko = json.loads((KO / f"{uid}.json").read_text(encoding="utf-8"))
        en = json.loads((EN / f"{uid}.json").read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        print(f"[오류] {uid}: 파일을 못 읽음 {e}")
        return 1
    for name, d in (("한글", ko), ("영문", en)):
        if d.get("title") != meta["title"]:
            errs.append(f"{name} 제목이 원문과 다름")
        cuts = d.get("cuts") or []
        if len(cuts) != len(meta["subs"]):
            errs.append(f"{name} 컷 수 {len(cuts)} ≠ {len(meta['subs'])}")
        for i, (c, s) in enumerate(zip(cuts, meta["subs"]), 1):
            if c.get("subtitle") != s:
                errs.append(f"{name} 컷 {i}: 자막이 원문과 다름")
            sc, mo = c.get("scene") or "", c.get("motion") or ""
            if not sc or not mo:
                errs.append(f"{name} 컷 {i}: 장면·움직임 빔")
                continue
            if name == "영문":
                if HANGUL.search(sc + mo):
                    errs.append(f"영문 컷 {i}: 한글 남음")
                if not 250 <= len(sc) <= 450:
                    errs.append(f"영문 컷 {i}: 장면 {len(sc)}자(250~450)")
                if len(mo) > 260:
                    errs.append(f"영문 컷 {i}: 움직임 {len(mo)}자(260 이하)")
                if not sc.rstrip().endswith(END):
                    errs.append(f"영문 컷 {i}: 장면 끝 문장 없음")
                low = sc.lower()
                has_box = "analysis box" in low
                if has_box and i not in meta["box_cuts"]:
                    errs.append(f"영문 컷 {i}: 상자는 컷 {meta['box_cuts']} 에서만")
                if has_box and BOX not in sc:
                    errs.append(f"영문 컷 {i}: 상자 공통 문구가 다름")
                if i in meta["box_cuts"] and not has_box:
                    warns.append(f"영문 컷 {i}: 장점 컷인데 상자가 없음")
                if not mo.startswith("The camera remains locked off."):
                    warns.append(f"영문 컷 {i}: 움직임이 'The camera remains locked off.' 로 시작하지 않음")
            else:
                if len(sc) > 130:
                    errs.append(f"한글 컷 {i}: 장면 {len(sc)}자(130 이하)")
                if len(mo) > 80:
                    errs.append(f"한글 컷 {i}: 움직임 {len(mo)}자(80 이하)")
                hits = pc.people_hits(sc + " " + mo)
                if hits:
                    warns.append(f"한글 컷 {i}: 사람 낱말 {hits}")
    for e in errs:
        print(f"[오류] {uid} {e}")
    for w in warns:
        print(f"[주의] {uid} {w}")
    print(f"{uid}: 오류 {len(errs)}, 주의 {len(warns)}")
    return 1 if errs else 0


if __name__ == "__main__":
    ids = sys.argv[1:] or sorted(SUBS)
    bad = sum(check(u) for u in ids)
    print(f"합계: {len(ids)}편 중 오류 있는 편 {bad}")
    sys.exit(1 if bad else 0)
