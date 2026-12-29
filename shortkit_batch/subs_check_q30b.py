"""숏폼 30편 9비트 자막 점검기 (2026-12-14 사용자 요구, 키트 밖 도구).

  <sec_env python> -X utf8 subs_check_q30b.py <q##.json | 폴더> [--json]

12-14 사용자 요구
- 비트를 9컷으로 늘리고 재생 시간을 약 5초 늘린다(지금 7~8컷 약 32~35초 → 9컷 약 37~41초).
- 컷 1 = 던지는 주제(궁금증), 컷 2~7 = 스토리 위주, 컷 8~9 = StatUpAi 장점.
  → StatUpAi 는 컷 8 에서 처음 나오고 많아야 두 번(두 번째는 컷 9). 컷 1~7 에는 쓰지 않는다.
- 이번 단계는 자막만 쓴다. 장면·움직임은 자막 확정 뒤.

입력 형식(초안): {"id": "q01", "title": "...", "value": "industry|academia",
  "cuts": [{"beat": 1, "subtitle": "윗줄 / 아랫줄"}, ... 9개], "story": "...", "verified": [...], "to_confirm": [...]}
키트 기획 형식({"title", "image_style", "cuts": [{"subtitle", "scene", "motion"}]})도 읽는다(자막만 본다).
종료 코드: 0 오류 없음, 1 오류 있음.
"""
import argparse
import collections
import json
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plan_check as pc  # noqa: E402

BRAND = pc.BRAND
N_CUTS = 9
TOTAL_MIN, TOTAL_MAX = 37.0, 46.5            # 낮은 어림(0.18)은 37 이상, 높은 어림(0.215)은 46.5 이하
TOTAL_SAFE_MIN, TOTAL_SAFE_LOW_MAX = 38.0, 41.5
CHARS_MAX, CHARS_MIN, CHARS_LOW = pc.CHARS_MAX, 12, 16
PRAISE = re.compile(r"최고|완벽|놀라운|놀랍|혁신|압도|최강|대단|끝내|짱")


def load(path: str):
    raw = open(path, "rb").read()
    E = []
    if raw.startswith(b"\xef\xbb\xbf"):
        E.append("UTF-8 BOM 이 있음")
    return json.loads(raw.decode("utf-8-sig")), E


def check(path: str, forbidden, meas) -> dict:
    E, W, info = [], [], {}
    try:
        d, e0 = load(path)
        E += e0
    except Exception as e:  # noqa: BLE001
        return {"file": path, "errors": [f"JSON 읽기 실패: {e}"], "warnings": [], "info": {}}
    title = str(d.get("title") or "").strip()
    if not title:
        E.append("title 이 비어 있음")
    cuts = d.get("cuts") or []
    n = len(cuts)
    if n != N_CUTS:
        E.append(f"컷 수 {n} ({N_CUTS} 이어야 함: 1 던지는 주제, 2~7 스토리, 8~9 장점)")
    brand_cuts, q_cuts, rows, tot, tot_hi = [], [], [], 0.0, 0.0
    for i, c in enumerate(cuts, 1):
        tag = f"컷 {i}"
        sub = str(c.get("subtitle") or "")
        if "beat" in c and c.get("beat") != i:
            E.append(f"{tag}: beat 번호 {c.get('beat')} 가 순서와 다름")
        if "|" in sub or "\n" in sub:
            E.append(f"{tag}: '|' 나 줄바꿈이 있음(컷 목록 칸이 깨짐)")
        if sub.count(" / ") != 1:
            E.append(f"{tag}: 자막을 ' / ' 하나로 두 줄로 나눠야 함")
        lines = [x.strip() for x in sub.split(" / ")]
        if any(not x for x in lines) or sub != sub.strip():
            E.append(f"{tag}: 빈 줄이나 앞뒤 공백")
        widths = [round(meas.width(x)) for x in lines]
        for x, wpx in zip(lines, widths):
            if wpx > pc.WIDTH_ERR:
                E.append(f"{tag}: 자막 한 줄 폭 {wpx}px > {pc.WIDTH_ERR}px (화면 720px): '{x}'")
            elif wpx > pc.WIDTH_WARN:
                W.append(f"{tag}: 자막 한 줄 폭 {wpx}px (빠듯함): '{x}'")
        k = pc.nonspace(pc.spoken(sub))
        if k > CHARS_MAX:
            E.append(f"{tag}: 대사 {k}자 > {CHARS_MAX}자(약 6초)")
        elif k < CHARS_MIN:
            E.append(f"{tag}: 대사 {k}자 < {CHARS_MIN}자(너무 짧음)")
        elif k < CHARS_LOW:
            W.append(f"{tag}: 대사 {k}자 < {CHARS_LOW}자(평균이 낮으면 목표 길이 미달)")
        for w in forbidden:
            if w in sub:
                E.append(f"{tag}: 금지 표현 '{w}'")
        if "스탯업" in sub or re.search(r"(?i)stat\s*up\s*ai", sub.replace(BRAND, "")):
            E.append(f"{tag}: 서비스 이름은 '{BRAND}' 그대로만")
        brand_cuts += [i] * sub.count(BRAND)
        if pc.QUANTUM.search(sub):
            q_cuts.append(i)
        if re.search(r"[0-9]", sub):
            W.append(f"{tag}: 자막에 숫자 — 목소리가 잘못 읽을 수 있음")
        if re.search(r"[A-Za-z]", sub.replace(BRAND, "").replace("AI", "").replace("SCI", "")):
            W.append(f"{tag}: 자막에 영문 — 목소리가 잘못 읽을 수 있음")
        m = PRAISE.search(sub)
        if m:
            W.append(f"{tag}: 막연한 칭찬 말 '{m.group(0)}'")
        tot += pc.cut_seconds(k, pc.SEC_PER_CHAR)
        tot_hi += pc.cut_seconds(k, pc.SEC_HIGH)
        rows.append({"cut": i, "chars": k, "widths": widths, "sub": sub})
    # StatUpAi 자리: 컷 8 에서 처음, 많아야 두 번, 두 번째는 컷 9
    if not brand_cuts:
        E.append(f"'{BRAND}' 가 자막에 없음 — 컷 8(장점 시작)에서 이름을 밝혀야 함")
    else:
        if brand_cuts[0] != 8:
            E.append(f"'{BRAND}' 가 처음 나오는 컷 {brand_cuts[0]} — 컷 8(장점 시작)이어야 함(컷 1~7 은 이야기)")
        if len(brand_cuts) > 2:
            E.append(f"'{BRAND}' 가 {len(brand_cuts)}번 (최대 2번: 컷 8 + 컷 9)")
        if len(brand_cuts) == 2 and brand_cuts != [8, 9]:
            E.append(f"'{BRAND}' 두 번 쓰면 컷 8·9 에 한 번씩 (지금 {brand_cuts})")
    if not q_cuts:
        E.append("양자 요소(양자·큐비트·중첩·얽힘·간섭)가 자막에 없음")
    elif len(q_cuts) < 2:
        W.append(f"양자 말이 든 자막이 컷 {q_cuts} 하나뿐")
    if n >= 1 and "?" not in str(cuts[0].get("subtitle") or ""):
        W.append("컷 1(던지는 주제)이 물음으로 끝나지 않음 — 궁금증을 여는 말인지 확인")
    if n >= N_CUTS and not pc.VALUE_HINT.search(str(cuts[-1].get("subtitle") or "")):
        W.append("마지막 컷에 고객 가치 말(AI 모델·논문·정확…)이 안 보임")
    tot, tot_hi = round(tot, 2), round(tot_hi, 2)
    if tot < TOTAL_MIN or tot_hi > TOTAL_MAX:
        E.append(f"길이 어림 {tot}~{tot_hi}초 (낮은 어림 {TOTAL_MIN} 이상, 높은 어림 {TOTAL_MAX} 이하)")
    elif tot < TOTAL_SAFE_MIN or tot > TOTAL_SAFE_LOW_MAX:
        W.append(f"길이 어림 {tot}~{tot_hi}초 (목표: 낮은 어림 {TOTAL_SAFE_MIN}~{TOTAL_SAFE_LOW_MAX})")
    info.update({"title": title, "cuts": n, "est_sec": tot, "est_sec_high": tot_hi,
                 "spoken_chars": sum(r["chars"] for r in rows), "chars": [r["chars"] for r in rows],
                 "brand_cuts": brand_cuts, "quantum_cuts": q_cuts,
                 "max_width": max((max(r["widths"]) for r in rows), default=0)})
    return {"file": path, "errors": E, "warnings": W, "info": info, "_rows": rows}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--kit", default=pc.DEFAULT_KIT)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            files += sorted(os.path.join(p, f) for f in os.listdir(p) if re.fullmatch(r"q\d\d\.json", f))
        else:
            files.append(p)
    forbidden, meas = pc.load_forbidden(a.kit), pc.Measure()
    res = [check(f, forbidden, meas) for f in files]
    # 여러 편을 함께 보면 같은 자막 줄이 다른 편에 되풀이되는지 본다
    if len(res) > 1:
        seen = collections.defaultdict(list)
        for r in res:
            for row in r.get("_rows", []):
                for line in row["sub"].split(" / "):
                    seen[line.strip()].append((os.path.basename(r["file"]), row["cut"]))
        for r in res:
            for row in r.get("_rows", []):
                for line in row["sub"].split(" / "):
                    where = [w for w in seen[line.strip()] if w[0] != os.path.basename(r["file"])]
                    if where and len(line.strip()) >= 8:
                        r["warnings"].append(f"컷 {row['cut']}: 같은 자막 줄이 다른 편에도 있음 {where[:3]} — '{line.strip()}'")
    for r in res:
        r.pop("_rows", None)
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        if meas.font is None:
            print("(PIL 없음: 자막 폭은 어림값. sec_env python 으로 돌리면 실제 글꼴로 잰다)")
        for r in res:
            i = r["info"]
            head = "통과" if not r["errors"] else f"오류 {len(r['errors'])}"
            print(f"\n[{head}] {os.path.basename(r['file'])}  {i.get('title', '')}  컷 {i.get('cuts', '?')} · "
                  f"어림 {i.get('est_sec', '?')}~{i.get('est_sec_high', '?')}초 · 대사 {i.get('spoken_chars', '?')}자 · "
                  f"글자 {i.get('chars', '')} · StatUpAi 컷 {i.get('brand_cuts', '')} · 양자 컷 {i.get('quantum_cuts', '')} · "
                  f"최대 폭 {i.get('max_width', '?')}px")
            for e in r["errors"]:
                print("  오류:", e)
            for w in r["warnings"]:
                print("  주의:", w)
        bad = sum(1 for r in res if r["errors"])
        print(f"\n합계: {len(res)}개 중 오류 있는 파일 {bad}개")
    return 1 if any(r["errors"] for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
