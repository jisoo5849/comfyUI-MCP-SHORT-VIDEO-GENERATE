"""숏폼 키트 30편(q30) 기획 점검기 — plan_check.py 를 바탕으로 2026-12-11 요구를 더한 판 (키트 밖 도구).

  <sec_env python> -X utf8 plan_check_q30.py <q##.json | 폴더> [--en] [--ko-dir <한글 기획 폴더>] [--json]

12-11 사용자 요구
- 자막 흐름: 1막(인문학 또는 양자 알고리즘) → 2막(StatUpAi 와의 연결고리) → 3막(StatUpAi 의 장점).
  마지막 컷에서 갑자기 'StatUpAi 가 좋아요'처럼 나오면 안 된다.
  → StatUpAi 는 1~2번. 처음 나오는 컷은 3번째 ~ (끝에서 두 번째 바로 앞) 컷(연결고리 자리), 두 번째는 마지막 컷에서만.
- 자막 없이 봐도 이해되게, 그래프나 표를 넣는다 → 한글 장면에 그래프·표·도식 말이 든 컷이 2개 미만이면 오류, 3개 미만이면 주의.

한글 기획(plans_q30) 검사: plan_check.py 와 같은 자막 폭·글자 수·길이 어림·금지 표현·사람 낱말·엔진 미리보기 + 위 두 가지.
영문 기획(plans_q30_en, --en): 장면·움직임에 한글이 없는지, 자막이 한글 기획과 같은지, 글자 없음 문구,
  카메라 고정·멈춤 문구, 영어 사람 낱말, 그래프 낱말 수. --no-llm 으로 키트에 바로 넣는 파일이다.
종료 코드: 0 오류 없음, 1 오류 있음.
"""
import argparse
import json
import os
import re
import sys

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plan_check as pc  # noqa: E402

BRAND = pc.BRAND
DEFAULT_KO_DIR = os.path.join(pc.DEFAULT_KIT, "output", "plans_q30")
GRAPH = re.compile(r"그래프|꺾은선|산점|히스토그램|분포|격자|칸|도표|흐름도|과녁|곡선|눈금판|저울|계단식|"
                   r"(?:높이|높낮이|길이)가 (?:다른|제각각인) (?:클레이 )?막대|막대 ?[여러두세네다섯]+ ?개|"
                   r"(?<![화살대목투발지좌])표(?:처럼| 판|판| 모양|로 |를 |가 |에 )")
NEG = re.compile(r"(?:숫자|글자|문자|라벨|로고|눈금|글씨|기호)(?:[·,/ ]+(?:숫자|글자|문자|라벨|로고|눈금|글씨|기호))*"
                 r"\s*(?:이|가|도|은|는)?\s*없[는음이고]")
TEXTY = [w for w in pc.TEXTY if w not in ("그래프", "차트", "기호")]
PRAISE = re.compile(r"최고|완벽|놀라운|놀랍|혁신|압도|최강|대단|끝내|짱")
EN_PEOPLE = re.compile(r"\b(?:person|people|man|men|woman|women|child|children|kid|kids|boy|girl|human|humans|hand|hands|"
                       r"finger|fingers|face|faces|scientist|scientists|researcher|researchers|doctor|doctors|patient|"
                       r"worker|workers|customer|customers|user|users|crowd|silhouette|player|players|driver|student|"
                       r"teacher|philosopher|king|queen|monk|scholar|astronomer|musician|craftsman|artisan)\b", re.I)
EN_SOFT = re.compile(r"\b(?:figure|figures|figurine|statue|mannequin|doll|puppet)\b", re.I)
EN_GRAPH = re.compile(r"chart|graph|plot|histogram|grid|table|tray|target|diagram|\bbars?\b|curve|balance scale|"
                      r"heatmap|staircase|flow", re.I)
NO_TEXT = re.compile(r"no (?:numbers|text|letters|labels|writing|symbols)", re.I)
HANGUL = re.compile(r"[가-힣ㄱ-ㅎㅏ-ㅣ]")


def brand_rule9(brand_cuts: list[int], n: int, E: list[str]) -> None:
    """12-14 9비트: 컷 8 에서 처음, 많아야 두 번(두 번째는 컷 9)."""
    if not brand_cuts:
        E.append(f"'{BRAND}' 가 자막에 없음 — 컷 8(장점 시작)에서 이름을 밝혀야 함")
        return
    if brand_cuts[0] != 8:
        E.append(f"'{BRAND}' 가 처음 나오는 컷 {brand_cuts[0]} — 컷 8 이어야 함(컷 1~7 은 이야기)")
    if len(brand_cuts) > 2:
        E.append(f"'{BRAND}' 가 {len(brand_cuts)}번 (최대 2번: 컷 8 + 컷 9)")
    if len(brand_cuts) == 2 and brand_cuts != [8, 9]:
        E.append(f"'{BRAND}' 두 번 쓰면 컷 8·9 에 한 번씩 (지금 {brand_cuts})")


def brand_rule(brand_cuts: list[int], n: int, E: list[str]) -> None:
    if not brand_cuts:
        E.append(f"'{BRAND}' 가 자막에 없음 — 2막(연결고리) 컷에서 이름을 밝히고 이어 줘야 함")
        return
    if len(brand_cuts) > 2:
        E.append(f"'{BRAND}' 가 {len(brand_cuts)}번 (최대 2번: 연결고리 컷 + 마지막 컷)")
    first, hi = brand_cuts[0], max(3, n - 2)
    if not 3 <= first <= hi:
        if first == n:
            E.append(f"'{BRAND}' 가 마지막 컷에서 처음 나옴 — 뜬금없는 마무리. 연결고리 컷(3~{hi})에서 먼저 이어 줘야 함")
        else:
            E.append(f"'{BRAND}' 가 처음 나오는 컷 {first} — 연결고리 자리(컷 3~{hi})여야 함")
    if len(brand_cuts) == 2:
        if brand_cuts[0] == brand_cuts[1]:
            E.append(f"컷 {brand_cuts[0]}: '{BRAND}' 를 한 컷에 두 번 씀")
        elif brand_cuts[1] != n:
            E.append(f"'{BRAND}' 두 번째는 마지막 컷에서만 (지금: 컷 {brand_cuts[1]})")


def load(path: str):
    raw = open(path, "rb").read()
    E = []
    if raw.startswith(b"\xef\xbb\xbf"):
        E.append("UTF-8 BOM 이 있음(키트가 기획 파일로 못 읽음)")
    return json.loads(raw.decode("utf-8-sig")), E


def check(path: str, a, forbidden, style, meas, eng) -> dict:
    E, W, info = [], [], {}
    name = os.path.basename(path)
    if not re.fullmatch(r"[A-Za-z0-9_.\-]+", name):
        E.append("파일 이름에 영문·숫자·_·-·. 말고 다른 글자가 있음")
    try:
        plan, e0 = load(path)
        E += e0
    except Exception as e:  # noqa: BLE001
        return {"file": path, "errors": [f"JSON 읽기 실패: {e}"], "warnings": [], "info": {}}
    extra = set(plan) - {"title", "image_style", "cuts"}
    if extra:
        E.append(f"키트가 모르는 칸: {sorted(extra)} (연출 메모는 meta 파일에)")
    title = str(plan.get("title") or "").strip()
    if not title:
        E.append("title 이 비어 있음")
    if str(plan.get("image_style") or "").strip() != style:
        E.append("image_style 이 워크플로 기본 화풍(노드 11)과 다름")
    cuts = plan.get("cuts")
    if not isinstance(cuts, list) or not cuts:
        E.append("cuts 가 없음")
        return {"file": path, "errors": E, "warnings": W, "info": info}
    ko = None
    if a.en:
        kp = os.path.join(a.ko_dir, name)
        try:
            ko, _ = load(kp)
        except Exception as e:  # noqa: BLE001
            E.append(f"짝이 되는 한글 기획을 못 읽음: {kp} ({e})")
        if ko is not None:
            if len(ko.get("cuts") or []) != len(cuts):
                E.append(f"컷 수가 한글 기획({len(ko.get('cuts') or [])})과 다름({len(cuts)})")
            if str(ko.get("title") or "").strip() != title:
                W.append("제목이 한글 기획과 다름")
    n = len(cuts)
    if a.beats9:
        if n != 9:
            E.append(f"컷 수 {n} (9비트판은 9컷: 1 주제, 2~7 스토리, 8~9 장점)")
    elif not 6 <= n <= 8:
        E.append(f"컷 수 {n} (6~8 이어야 함)")
    elif n == 6:
        W.append("컷 수 6 (세 막을 담기엔 빠듯함, 보통 7~8)")
    brand_cuts, q_cuts, g_cuts, tot, tot_hi, rows = [], [], [], 0.0, 0.0, []
    for i, c in enumerate(cuts, 1):
        sub = str(c.get("subtitle") or "")
        scene = str(c.get("scene") or "").strip()
        motion = str(c.get("motion") or "").strip()
        tag = f"컷 {i}"
        extra_c = set(c) - {"subtitle", "scene", "motion"}
        if extra_c:
            E.append(f"{tag}: 키트가 모르는 칸 {sorted(extra_c)}")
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
            if wpx > pc.WIDTH_ERR:
                E.append(f"{tag}: 자막 한 줄 폭 {wpx}px > {pc.WIDTH_ERR}px (화면 720px): '{x}'")
            elif wpx > pc.WIDTH_WARN:
                W.append(f"{tag}: 자막 한 줄 폭 {wpx}px (빠듯함): '{x}'")
        k = pc.nonspace(pc.spoken(sub))
        if k > pc.CHARS_MAX:
            E.append(f"{tag}: 대사 {k}자 > {pc.CHARS_MAX}자(약 6초). 컷을 나누거나 줄이기")
        elif k < pc.CHARS_MIN:
            E.append(f"{tag}: 대사 {k}자 < {pc.CHARS_MIN}자(너무 짧음)")
        elif k < pc.CHARS_LOW:
            W.append(f"{tag}: 대사 {k}자 < {pc.CHARS_LOW}자(평균이 낮으면 30초 미달)")
        for w in forbidden:
            if w in sub:
                E.append(f"{tag}: 금지 표현 '{w}' (자막·대사)")
            if w in scene or w in motion:
                W.append(f"{tag}: 장면·움직임에 금지 표현 '{w}'")
        if "스탯업" in sub or re.search(r"(?i)stat\s*up\s*ai", sub.replace(BRAND, "")):
            E.append(f"{tag}: 서비스 이름은 '{BRAND}' 그대로만(한글 발음·다른 표기 금지)")
        brand_cuts += [i] * sub.count(BRAND)
        if pc.QUANTUM.search(sub):
            q_cuts.append(i)
        if re.search(r"[0-9]", sub):
            W.append(f"{tag}: 자막에 숫자 — 목소리가 잘못 읽을 수 있음, 확인 필요 대상")
        if PRAISE.search(sub):
            W.append(f"{tag}: 막연한 칭찬 말 '{PRAISE.search(sub).group(0)}' — 무엇이 왜 나아지는지로")
        if ko is not None and i <= len(ko.get("cuts") or []):
            if str(ko["cuts"][i - 1].get("subtitle") or "") != sub:
                E.append(f"{tag}: 자막이 한글 기획과 다름")
        if not scene:
            E.append(f"{tag}: scene 이 비어 있음")
        if not motion:
            E.append(f"{tag}: motion 이 비어 있음")
        if a.en:
            for fld, val in (("scene", scene), ("motion", motion)):
                if HANGUL.search(val):
                    E.append(f"{tag} {fld}: 한글이 있음(--no-llm 은 영문만)")
                m = EN_PEOPLE.search(val)
                if m:
                    E.append(f"{tag} {fld}: 사람으로 읽히는 낱말 '{m.group(0)}' (화풍이 no people)")
                m = EN_SOFT.search(val)
                if m:
                    W.append(f"{tag} {fld}: 사람 모양으로 그려질 수 있는 낱말 '{m.group(0)}'")
            if not NO_TEXT.search(scene):
                W.append(f"{tag} scene: 'No numbers, letters, or labels' 같은 글자 없음 문구가 없음")
            if not motion.startswith("The camera remains locked off"):
                W.append(f"{tag} motion: 'The camera remains locked off.' 로 시작하지 않음")
            if not re.search(r"(holds|hold|stays|stay|rests|rest) still\.?$", motion):
                W.append(f"{tag} motion: '... then everything holds still.' 처럼 멈춤으로 끝나지 않음")
            if len(scene) > 480:
                W.append(f"{tag} scene {len(scene)}자(영문, 길면 그림 모델이 뒤쪽을 흘림)")
            if len(motion) > 260:
                W.append(f"{tag} motion {len(motion)}자(동작 하나로 짧게)")
            if EN_GRAPH.search(scene):
                g_cuts.append(i)
            if re.search(r"\b(zoom|pan|dolly|tilt|orbit|tracking)\b", motion, re.I):
                W.append(f"{tag} motion: 카메라 움직임 말(워크플로 공통이 'Static camera')")
        else:
            if HANGUL.search(scene) is None:
                W.append(f"{tag} scene: 한글 기획인데 장면이 한글이 아님")
            if len(scene) > 130:
                W.append(f"{tag}: scene {len(scene)}자(한 줄로 짧게)")
            if len(motion) > 80:
                W.append(f"{tag}: motion {len(motion)}자(동작 하나로 짧게)")
            for fld, val in (("scene", scene), ("motion", motion)):
                ph = pc.people_hits(val)
                if ph:
                    E.append(f"{tag} {fld}: 사람으로 읽히는 낱말 {ph} (화풍이 no people)")
                for rx in pc.TWO_PEOPLE:
                    m = rx.search(val)
                    if m:
                        E.append(f"{tag} {fld}: 엔진이 두 사람 이상으로 읽는 꼴 '{m.group(0)}'")
                for w, why in pc.SUBSTR_TRAPS.items():
                    if w in val:
                        W.append(f"{tag} {fld}: '{w}' - {why}")
                if re.search(r"[A-Za-z]", val):
                    W.append(f"{tag} {fld}: 영문 글자가 있음(그림에 글자가 찍힐 수 있음)")
                if "카메라" in val and "카메라는 고정" not in val:
                    W.append(f"{tag} {fld}: 카메라 움직임 말(워크플로 공통이 'Static camera')")
            plain = NEG.sub("", scene)
            tx = [w for w in TEXTY if w in plain]
            if tx:
                W.append(f"{tag} scene: 글자가 그려지기 쉬운 말 {tx}")
            if GRAPH.search(scene):
                g_cuts.append(i)
            pe, pm = eng.probe(scene), eng.probe(motion)
            if pe.get("skip") == "person" or pm.get("skip") == "person":
                E.append(f"{tag}: 엔진이 사람이 있는 장면으로 읽음(skip_reason=person)")
            if pe.get("route"):
                W.append(f"{tag} scene: 엔진 분야 '{pe['route']}' (LLM 길에서 제품·실내·풍경 촬영 규칙이 붙음)")
        s18, shi = pc.cut_seconds(k, pc.SEC_PER_CHAR), pc.cut_seconds(k, pc.SEC_HIGH)
        tot += s18
        tot_hi += shi
        rows.append({"cut": i, "chars": k, "widths": widths})
    (brand_rule9 if a.beats9 else brand_rule)(brand_cuts, n, E)
    if a.beats9 and not a.en:
        sp = os.path.join(HERE, "q30", "subs9", name)
        try:
            subs9, _ = load(sp)
            want = [str(c.get("subtitle") or "") for c in subs9.get("cuts") or []]
            got = [str(c.get("subtitle") or "") for c in cuts]
            for k, (w_, g_) in enumerate(zip(want, got), 1):
                if w_ != g_:
                    E.append(f"컷 {k}: 자막이 확정 자막 초안(q30/subs9)과 다름")
            if str(subs9.get("title") or "").strip() != title:
                W.append("제목이 확정 자막 초안(q30/subs9)과 다름")
        except Exception as e:  # noqa: BLE001
            W.append(f"확정 자막 초안을 못 읽음: {sp} ({e})")
    if not q_cuts:
        E.append("양자 요소(양자·큐비트·중첩·얽힘·간섭)가 자막에 없음")
    elif len(q_cuts) < 2:
        W.append(f"양자 말이 든 자막이 컷 {q_cuts} 하나뿐")
    if not pc.VALUE_HINT.search(str(cuts[-1].get("subtitle") or "")):
        W.append("마지막 컷에 고객 가치 말(AI 모델·논문·정확…)이 안 보임")
    if len(g_cuts) < 2:
        E.append(f"그래프·표·도식 장면이 {len(g_cuts)}컷 — 자막 없이 이해되게 2컷 이상(권장 3컷 이상)")
    elif len(g_cuts) < 3:
        W.append(f"그래프·표·도식 장면이 {len(g_cuts)}컷 (권장 3컷 이상)")
    tot, tot_hi = round(tot, 2), round(tot_hi, 2)
    if a.beats9:
        if tot < 37.0 or tot_hi > 46.5:
            E.append(f"길이 어림 {tot}~{tot_hi}초 (9비트판: 낮은 어림 37 이상, 높은 어림 46.5 이하)")
        elif tot < 38.0 or tot > 41.5:
            W.append(f"길이 어림 {tot}~{tot_hi}초 (9비트판 목표: 낮은 어림 38~41.5)")
    elif tot < pc.TOTAL_MIN or tot_hi > pc.TOTAL_MAX:
        E.append(f"길이 어림 {tot}~{tot_hi}초 (낮은 어림 30초 이상, 높은 어림 41초 이하여야 함)")
    elif tot < pc.TOTAL_SAFE_MIN or tot_hi > pc.TOTAL_SAFE_MAX:
        W.append(f"길이 어림 {tot}~{tot_hi}초 (경계에 가까움, 실측에서 30~40초를 벗어날 수 있음)")
    info.update({"title": title, "cuts": n, "est_sec": tot, "est_sec_high": tot_hi,
                 "spoken_chars": sum(r["chars"] for r in rows), "chars": [r["chars"] for r in rows],
                 "brand_cuts": brand_cuts, "quantum_cuts": q_cuts, "graph_cuts": g_cuts,
                 "max_width": max((max(r["widths"]) for r in rows), default=0)})
    return {"file": path, "errors": E, "warnings": W, "info": info}


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--kit", default=pc.DEFAULT_KIT)
    ap.add_argument("--en", action="store_true", help="영문 기획(plans_q30_en) 검사")
    ap.add_argument("--ko-dir", default=DEFAULT_KO_DIR, help="--en 일 때 짝이 되는 한글 기획 폴더")
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--beats9", action="store_true",
                    help="12-14 9비트판(9컷, StatUpAi 는 컷 8 에서 처음, 길이 37~46.5초). --ko-dir 기본이 plans_q30b 가 됨")
    a = ap.parse_args()
    if a.beats9 and a.ko_dir == DEFAULT_KO_DIR:
        a.ko_dir = os.path.join(pc.DEFAULT_KIT, "output", "plans_q30b")
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            files += sorted(os.path.join(p, f) for f in os.listdir(p) if re.fullmatch(r"q\d\d\.json", f))
        else:
            files.append(p)
    forbidden, style, meas = pc.load_forbidden(a.kit), pc.load_default_style(a.kit), pc.Measure()
    eng = pc.Engine(a.kit) if not a.en else type("NoEng", (), {"ok": True, "probe": lambda self, t: {}})()
    res = [check(f, a, forbidden, style, meas, eng) for f in files]
    if a.json:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        if meas.font is None:
            print("(PIL 없음: 자막 폭은 어림값. sec_env python 으로 돌리면 실제 글꼴로 잰다)")
        if not a.en and not getattr(eng, "ok", False):
            print(f"(엔진 미리보기 못 함: {getattr(eng, 'err', '')})")
        for r in res:
            i = r["info"]
            head = "통과" if not r["errors"] else f"오류 {len(r['errors'])}"
            print(f"\n[{head}] {os.path.basename(r['file'])}  {i.get('title', '')}  컷 {i.get('cuts', '?')} · "
                  f"어림 {i.get('est_sec', '?')}~{i.get('est_sec_high', '?')}초 · 대사 {i.get('spoken_chars', '?')}자 · "
                  f"글자 {i.get('chars', '')} · StatUpAi 컷 {i.get('brand_cuts', '')} · 양자 컷 {i.get('quantum_cuts', '')} · "
                  f"그래프 컷 {i.get('graph_cuts', '')} · 최대 폭 {i.get('max_width', '?')}px")
            for e in r["errors"]:
                print("  오류:", e)
            for w in r["warnings"]:
                print("  주의:", w)
        bad = sum(1 for r in res if r["errors"])
        print(f"\n합계: {len(res)}개 중 오류 있는 파일 {bad}개")
    return 1 if any(r["errors"] for r in res) else 0


if __name__ == "__main__":
    sys.exit(main())
