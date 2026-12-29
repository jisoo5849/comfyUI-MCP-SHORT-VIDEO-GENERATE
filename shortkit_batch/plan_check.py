"""숏폼 기초 키트 기획 파일 점검기 (70편 묶음용, 키트 밖 도구).

  <sec_env python> -X utf8 plan_check.py <plan.json | 폴더> [--kit <키트 폴더>] [--json]

- 키트 규칙을 키트에서 직접 읽는다: 금지 표현(rules/message_rules.md 의 forbidden 블록),
  기본 화풍(workflows/shorts_kit_api.json 노드 11).
- 엔진 미리보기: 키트 엔진(preprod/engine)의 crew.skip_reason · crew.route · primacy.request_facts 를
  LLM 없이 불러, 장면·움직임 글을 엔진이 어떻게 읽는지(사람으로 읽힘, 제품·실내·풍경 분야, 구도 사실) 보여 준다.
- 자막 폭: 최종 영상 720px, DrawText+ 42px. NotoSansKR Bold 42px 로 잰다(PIL 필요, sec_env 에 있음).
- 길이 어림: 목소리 실측은 글이 달라 공백 뺀 글자당 약 0.18~0.215초(키트 기본 컷 목록 실측 0.18, 예시 기획 24.5초 → 약 0.21).
  컷 길이 = 대사 + 0.5초를 0.25초 단위로 올림. 낮은 어림(0.18)이 30초 이상, 높은 어림(0.215)이 41초 이하여야 통과.
  최종 판정은 키트 5단계(to_cutlist.py)의 실측 '영상 합계'다.
종료 코드: 0 오류 없음, 1 오류 있음.
"""
import argparse
import json
import math
import os
import re
import sys

sys.dont_write_bytecode = True   # 키트 엔진 폴더에 __pycache__ 를 남기지 않는다
DEFAULT_KIT = r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1"
FONT_PATH = r"C:\Windows\Fonts\NotoSansKR-VF.ttf"
FONT_PX = 42
WIDTH_ERR, WIDTH_WARN = 680, 640          # 720px 화면, 가운데 정렬
CHARS_MAX, CHARS_LOW, CHARS_MIN = 27, 18, 12
SEC_PER_CHAR, KIT_SEC_PER_CHAR, SEC_HIGH, PAD = 0.18, 0.21, 0.215, 0.5
TOTAL_MIN, TOTAL_MAX = 30.0, 41.0          # 낮은 어림(0.18)은 30 이상, 높은 어림(0.215)은 41 이하
TOTAL_SAFE_MIN, TOTAL_SAFE_MAX = 31.0, 40.0
BRAND = "StatUpAi"
QUANTUM = re.compile(r"양자|큐비트|중첩|얽힘|간섭")
VALUE_HINT = re.compile(r"AI ?모델|논문|SCI|연구 결과|정확")
# 사람으로 읽히는 낱말(엔진 목록 + 화풍의 'no people' 에 맞춰 더함). 낱말 단위 + 조사 하나까지 본다
PEOPLE = ["사람", "인물", "모델", "소녀", "소년", "남자", "여자", "아이", "손님", "점원", "사장", "커플", "가족", "친구",
          "주인공", "청년", "노인", "마법사", "여행자", "아기", "학생", "연구원", "연구자", "과학자", "전문가", "의사", "환자",
          "박사", "철학자", "화가", "선생님", "고객", "직원", "사용자", "손", "얼굴", "눈동자"]
PARTICLE = r"(?:이|가|은|는|을|를|의|와|과|도|에|로|으로|에게|한테|들|들이|들은|들을|들의|처럼|만)?"
# 엔진에서 '두 사람 이상'을 강제하는 꼴 (engine 정밀 분석 key facts)
TWO_PEOPLE = [re.compile(r"(에게|한테)"), re.compile(r"[가-힣]+(와|과) 함께"),
              re.compile(r"(?<!밝혀 )(?<!보여 )(?<!비춰 )(?<!밝혀)(?<!보여)(?<!비춰)[가-힣]*(아|어|해|와) ?주는"),
              re.compile(r"두 ?(사람|명)|둘이")]
TEXTY = ["글자", "숫자", "문자", "텍스트", "로고", "간판", "라벨", "표지판", "제목", "문서", "신문", "화면", "모니터",
         "그래프", "차트", "보고서", "리포트", "수식", "기호", "표지", "책장", "편지", "메모", "목록", "체크리스트", "버튼"]
SUBSTR_TRAPS = {"망원경": "엔진이 '먼 구도(wide shot)'로 읽음(원경)", "홀로그램": "엔진이 'no other people' 사실을 붙임(홀로)",
                "실루엣": "엔진이 '얼굴 가림' 사실을 붙임"}


def load_forbidden(kit: str) -> list[str]:
    t = open(os.path.join(kit, "rules", "message_rules.md"), encoding="utf-8").read()
    m = re.search(r"```forbidden\n(.*?)```", t, re.S)
    return [w.strip() for w in (m.group(1) if m else "").splitlines() if w.strip()]


def load_default_style(kit: str) -> str:
    a = json.load(open(os.path.join(kit, "workflows", "shorts_kit_api.json"), encoding="utf-8"))
    return a["11"]["inputs"]["value"].strip()


def spoken(sub: str) -> str:
    up, _, low = sub.partition(" / ")
    return re.sub(r"(?i)stat\s*up\s*ai", "스탯업에이아이", f"{up} {low}")


def nonspace(s: str) -> int:
    return len(re.sub(r"\s", "", s))


def cut_seconds(n: int, per: float) -> float:
    return math.ceil((n * per + PAD) * 4) / 4


class Measure:
    def __init__(self):
        self.font = None
        try:
            from PIL import ImageFont
            f = ImageFont.truetype(FONT_PATH, FONT_PX)
            try:
                f.set_variation_by_name("Bold")
            except Exception:
                pass
            self.font = f
        except Exception:
            self.font = None

    def width(self, s: str) -> float:
        if self.font is not None:
            return float(self.font.getlength(s))
        w = 0.0                                    # PIL 이 없을 때 어림
        for ch in s:
            if "가" <= ch <= "힣" or ord(ch) > 0x2E80:
                w += 1.0
            elif ch == " ":
                w += 0.23
            elif ch.isupper():
                w += 0.62
            elif ch.isalnum():
                w += 0.55
            else:
                w += 0.32
        return w * FONT_PX


class Engine:
    def __init__(self, kit: str):
        self.ok = False
        try:
            sys.path.insert(0, os.path.join(kit, "preprod", "engine"))
            from app import crew, primacy  # noqa: E402
            self.crew, self.primacy, self.ok = crew, primacy, True
        except Exception as e:  # noqa: BLE001
            self.err = f"{type(e).__name__}: {e}"

    def probe(self, text: str) -> dict:
        if not self.ok:
            return {}
        out = {}
        try:
            out["skip"] = self.crew.skip_reason(text, "")
            r = self.crew.route(text, "")
            out["route"] = r["category"] if r else None
        except Exception as e:  # noqa: BLE001
            out["route_err"] = str(e)
        try:
            line = self.primacy.facts_line(self.primacy.request_facts(text))
            out["facts"] = line.split("below):", 1)[-1].strip() if line else ""
        except Exception as e:  # noqa: BLE001
            out["facts_err"] = str(e)
        return out


def people_hits(text: str) -> list[str]:
    hits = []
    for w in PEOPLE:
        if re.search(rf"(?<![가-힣]){w}{PARTICLE}(?![가-힣])", text):
            hits.append(w)
    return hits


def check(path: str, kit: str, forbidden: list[str], style: str, meas: Measure, eng: Engine) -> dict:
    E, W, info = [], [], {}
    name = os.path.basename(path)
    if not re.fullmatch(r"[A-Za-z0-9_.\-]+", name):
        E.append("파일 이름에 영문·숫자·_·-·. 말고 다른 글자가 있음")
    raw = open(path, "rb").read()
    if raw.startswith(b"\xef\xbb\xbf"):
        E.append("UTF-8 BOM 이 있음(키트가 기획 파일로 못 읽음)")
    try:
        plan = json.loads(raw.decode("utf-8-sig"))
    except Exception as e:  # noqa: BLE001
        return {"file": path, "errors": [f"JSON 읽기 실패: {e}"], "warnings": [], "info": {}}
    extra = set(plan) - {"title", "image_style", "cuts"}
    if extra:
        W.append(f"쓰지 않는 칸: {sorted(extra)}")
    title = str(plan.get("title") or "").strip()
    if not title:
        E.append("title 이 비어 있음")
    for w in forbidden:
        if w in title:
            W.append(f"제목에 금지 표현 '{w}'")
    if str(plan.get("image_style") or "").strip() != style:
        E.append("image_style 이 워크플로 기본 화풍(노드 11)과 다름")
    cuts = plan.get("cuts")
    if not isinstance(cuts, list) or not cuts:
        E.append("cuts 가 없음")
        return {"file": path, "errors": E, "warnings": W, "info": info}
    n = len(cuts)
    if not 6 <= n <= 8:
        E.append(f"컷 수 {n} (6~8 이어야 함)")
    elif n != 7:
        W.append(f"컷 수 {n} (기본 7)")
    brand_cuts, q_cuts, tot, tot_kit, tot_hi, rows = [], [], 0.0, 0.0, 0.0, []
    for i, c in enumerate(cuts, 1):
        sub = str(c.get("subtitle") or "")
        scene = str(c.get("scene") or "").strip()
        motion = str(c.get("motion") or "").strip()
        tag = f"컷 {i}"
        for fld, val in (("subtitle", sub), ("scene", scene), ("motion", motion)):
            if "|" in val or "\n" in val:
                E.append(f"{tag} {fld}: '|' 나 줄바꿈이 있음(컷 목록 칸이 깨짐)")
        if sub.count(" / ") != 1:
            E.append(f"{tag}: 자막을 ' / ' 하나로 두 줄로 나눠야 함")
        lines = [x.strip() for x in sub.split(" / ")]
        if any(not x for x in lines) or sub != sub.strip():
            E.append(f"{tag}: 빈 줄이나 앞뒤 공백")
        widths = [round(meas.width(x)) for x in lines]
        for x, wpx in zip(lines, widths):
            if wpx > WIDTH_ERR:
                E.append(f"{tag}: 자막 한 줄 폭 {wpx}px > {WIDTH_ERR}px (화면 720px): '{x}'")
            elif wpx > WIDTH_WARN:
                W.append(f"{tag}: 자막 한 줄 폭 {wpx}px (빠듯함): '{x}'")
        k = nonspace(spoken(sub))
        if k > CHARS_MAX:
            E.append(f"{tag}: 대사 {k}자 > {CHARS_MAX}자(약 6초). 컷을 나누거나 줄이기")
        elif k < CHARS_MIN:
            E.append(f"{tag}: 대사 {k}자 < {CHARS_MIN}자(너무 짧음)")
        elif k < CHARS_LOW:
            W.append(f"{tag}: 대사 {k}자 < {CHARS_LOW}자(평균이 낮으면 30초 미달)")
        for w in forbidden:
            if w in sub:
                E.append(f"{tag}: 금지 표현 '{w}' (자막·대사)")
            if w in scene or w in motion:
                W.append(f"{tag}: 장면·움직임에 금지 표현 '{w}' (자막은 아니지만 피하기)")
        if "스탯업" in sub or re.search(r"(?i)stat\s*up\s*ai", sub.replace(BRAND, "")):
            E.append(f"{tag}: 서비스 이름은 '{BRAND}' 그대로만(한글 발음·다른 표기 금지)")
        if BRAND in sub:
            brand_cuts += [i] * sub.count(BRAND)
        if QUANTUM.search(sub):
            q_cuts.append(i)
        if not scene:
            E.append(f"{tag}: scene 이 비어 있음")
        if not motion:
            E.append(f"{tag}: motion 이 비어 있음(이 묶음에서는 채움)")
        if len(scene) > 110:
            W.append(f"{tag}: scene {len(scene)}자(한 줄로 짧게)")
        if len(motion) > 80:
            W.append(f"{tag}: motion {len(motion)}자(동작 하나로 짧게)")
        for fld, val in (("scene", scene), ("motion", motion)):
            ph = people_hits(val)
            if ph:
                E.append(f"{tag} {fld}: 사람으로 읽히는 낱말 {ph} (화풍이 no people)")
            for rx in TWO_PEOPLE:
                m = rx.search(val)
                if m:
                    E.append(f"{tag} {fld}: 엔진이 두 사람 이상으로 읽는 꼴 '{m.group(0)}'")
            for w, why in SUBSTR_TRAPS.items():
                if w in val:
                    W.append(f"{tag} {fld}: '{w}' - {why}")
            if re.search(r"[A-Za-z]", val):
                W.append(f"{tag} {fld}: 영문 글자가 있음(그림에 글자가 찍힐 수 있음)")
            if "카메라" in val and "카메라는 고정" not in val:
                W.append(f"{tag} {fld}: 카메라 움직임 말(워크플로 공통이 'Static camera')")
        tx = [w for w in TEXTY if w in scene]
        if tx:
            W.append(f"{tag} scene: 글자가 그려지기 쉬운 말 {tx}")
        pe, pm = eng.probe(scene), eng.probe(motion)
        if pe.get("skip") == "person" or pm.get("skip") == "person":
            E.append(f"{tag}: 엔진이 사람이 있는 장면으로 읽음(skip_reason=person)")
        if pe.get("route"):
            W.append(f"{tag} scene: 엔진 분야 '{pe['route']}' (제품·실내·풍경 촬영 규칙이 붙음)")
        for fld, p in (("scene", pe), ("motion", pm)):
            f = (p.get("facts") or "").strip()
            if f and not re.fullmatch(r"the camera is locked off[^.]*\.?", f):
                W.append(f"{tag} {fld}: 엔진이 붙이는 사실: {f}")
        s18, s21, shi = cut_seconds(k, SEC_PER_CHAR), cut_seconds(k, KIT_SEC_PER_CHAR), cut_seconds(k, SEC_HIGH)
        tot += s18
        tot_kit += s21
        tot_hi += shi
        rows.append({"cut": i, "chars": k, "sec": s18, "widths": widths})
    if brand_cuts != [n]:
        E.append(f"'{BRAND}' 는 마지막 컷에 한 번만(지금: 컷 {brand_cuts or '없음'})")
    if not q_cuts:
        E.append("양자 요소(양자·큐비트·중첩·얽힘·간섭)가 자막에 없음")
    if cuts and not VALUE_HINT.search(str(cuts[-1].get("subtitle") or "")):
        W.append("마지막 컷에 고객 가치 말(AI 모델·논문·정확…)이 안 보임")
    tot, tot_kit, tot_hi = round(tot, 2), round(tot_kit, 2), round(tot_hi, 2)
    if tot < TOTAL_MIN or tot_hi > TOTAL_MAX:
        E.append(f"길이 어림 {tot}~{tot_hi}초 (낮은 어림 30초 이상, 높은 어림 41초 이하여야 함)")
    elif tot < TOTAL_SAFE_MIN or tot_hi > TOTAL_SAFE_MAX:
        W.append(f"길이 어림 {tot}~{tot_hi}초 (경계에 가까움, 실측에서 30~40초를 벗어날 수 있음)")
    info.update({"title": title, "cuts": n, "est_sec": tot, "est_sec_high": tot_hi, "kit_est_sec": tot_kit, "spoken_chars": sum(r["chars"] for r in rows), "quantum_cuts": q_cuts,
                 "chars": [r["chars"] for r in rows], "max_width": max((max(r["widths"]) for r in rows), default=0)})
    return {"file": path, "errors": E, "warnings": W, "info": info}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--kit", default=DEFAULT_KIT)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            files += sorted(os.path.join(p, f) for f in os.listdir(p) if f.endswith(".json"))
        else:
            files.append(p)
    forbidden, style, meas, eng = load_forbidden(a.kit), load_default_style(a.kit), Measure(), Engine(a.kit)
    res = [check(f, a.kit, forbidden, style, meas, eng) for f in files]
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        if meas.font is None:
            print("(PIL 없음: 자막 폭은 어림값. sec_env python 으로 돌리면 실제 글꼴로 잰다)")
        if not eng.ok:
            print(f"(엔진 미리보기 못 함: {getattr(eng, 'err', '')})")
        for r in res:
            i = r["info"]
            head = "통과" if not r["errors"] else f"오류 {len(r['errors'])}"
            print(f"\n[{head}] {os.path.basename(r['file'])}  {i.get('title', '')}  "
                  f"컷 {i.get('cuts', '?')} · 어림 {i.get('est_sec', '?')}~{i.get('est_sec_high', '?')}초 · 대사 {i.get('spoken_chars', '?')}자 · "
                  f"글자 {i.get('chars', '')} · 최대 폭 {i.get('max_width', '?')}px")
            for e in r["errors"]:
                print("  오류:", e)
            for w in r["warnings"]:
                print("  주의:", w)
        bad = sum(1 for r in res if r["errors"])
        print(f"\n합계: {len(res)}개 중 오류 있는 파일 {bad}개")
    return 1 if any(r["errors"] for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
