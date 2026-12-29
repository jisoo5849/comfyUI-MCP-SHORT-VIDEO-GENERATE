"""어린이 양자 숏폼 쉬운설명판 15편(12-18, j01~j15) 점검기.

  python check_j.py --subs j01      # 자막만 (kids15j/subs/j01.json)
  python check_j.py j01             # 자막 + 한글·영문 기획 (키트 output/plans_j15·plans_j15_en)
  python check_j.py j01 --mark      # 오류 0 이면 kids15j/ready/j01.ok 를 남김(생성 체인이 이걸 기다림)
  python check_j.py                 # 있는 편 모두

틀(사용자 12-17): 10컷. 컷 1 주제 제시(질문) → 컷 2~7 스토리 → 컷 8~9 StatUpAi 장점 → 컷 10 마케팅 문구 → Elixir 카드 2초(자동).
- 스토리(컷 1~7)가 완성 영상 길이의 2/3 이상. StatUpAi 는 컷 8 에서 처음, 컷 10 에도 나옴, 컷 1~7 에는 없음.
- 완성 40~50초 → 컷 합 어림(0.18초/자) 40.5~44.25초(실측이 1~3초 늘 수 있음).
- 8세 눈높이: kids15/vocab.json 의 금지 말(없으면 아래 기본 목록)이 자막에 있으면 오류.
- 영문 움직임은 "The camera remains locked off and nothing enters the frame." 로 시작(12-17 11편 손 등장 뒤 규칙).
"""
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent))
import plan_check as pc  # noqa: E402

KIT_DIR = r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT = Path(KIT_DIR) / "output"
KO, EN = OUT / "plans_j15", OUT / "plans_j15_en"
SUBS_DIR, READY = HERE / "subs", HERE / "ready"
BOX = ("a rounded white clay analysis box glowing softly mint-green, with a small transparent glass sphere "
       "holding a tiny golden arrow on its lid, no logo or text on it")
END = "No numbers, letters, or labels anywhere."
MOTION_START = "The camera remains locked off and nothing enters the frame."
HANGUL = re.compile(r"[가-힣ㄱ-ㅎ]")
N_CUTS, BOX_CUTS, STORY_END = 10, [8, 9, 10], 7
CARD, TAIL = 2.0, 0.625
TOTAL_LO, TOTAL_HI, TOTAL_WARN = 40.5, 43.75, 43.25  # 12-17 실측이 어림보다 2~6초 길었음
RATIO_MARGIN = 0.5
DEFAULT_BANNED = ["확률", "분포", "최적화", "최적", "변수", "머신러닝", "머신 러닝", "모델", "검증", "논문", "SCI", "커널",
                  "회로", "하이브리드", "중첩", "얽힘", "간섭", "측정", "붕괴", "파동", "시뮬레이션", "인코딩", "매개변수",
                  "파라미터", "회귀", "군집", "차원", "벡터", "행렬", "연산", "함수", "지표", "타당도", "신뢰도", "요인",
                  "큐비트", "어닐링", "터널링", "고전 컴퓨터", "고전컴퓨터", "고전적", "상보성", "통계", "패턴", "오차"]
# 영문 움직임: 손·사람이 들어오거나 새 물체가 생기기 쉬운 말(11편 컷 8·10 손, 9편 뚜껑·날아감, 7편 솟음)
MOTION_BAD = [r"\bhands?\b", r"\bfingers?\b", r"\bperson\b", r"\bpeople\b", r"\btweezers\b", r"\bbrush", r"\bpaint",
              r"\bpours?\b", r"\bplaces?\b", r"\bdrops? in", r"\blifts?\b", r"\bpicks? up", r"\bstack", r"\bpiles? up",
              r"\bfl(y|ies|ying)\b", r"\bfloats? (away|up|off)", r"\bsmoke\b", r"\bsteam\b", r"\bmist\b", r"\bvapou?r\b",
              r"\bopens?\b", r"\bopening\b", r"\bgrows?\b", r"\bgrowing\b", r"\brises?\b", r"\brising\b", r"\bfills? up",
              r"\bappears?\b", r"\bemerges?\b", r"\benters?\b(?! the frame)", r"\bmoves? (in|into|across)", r"\brolls? (in|into)"]
SCENE_PEOPLE = [r"\bperson\b", r"\bpeople\b", r"\bhands?\b", r"\bfingers?\b", r"\bfaces?\b", r"\bscientist", r"\bfigure\b",
                r"\bfigurines?\b", r"\bstatues?\b", r"\bdolls?\b", r"\bchild", r"\bkids?\b", r"\bboy\b", r"\bgirl\b",
                r"\bman\b", r"\bwoman\b", r"\btweezers\b", r"\bbrush"]
SCENE_FLAME = [r"\bbars?\b", r"\brods?\b", r"\bsticks?\b", r"\btubes?\b", r"\bwicks?\b", r"\bcandles?\b", r"\bflames?\b", r"\btorch", r"\bfire\b"]
SCENE_TEXTY = [r"\bbooks?\b", r"\bpapers?\b", r"\bpages?\b", r"\bsigns?\b", r"\bscreens?\b", r"\bmonitors?\b", r"\bmaps?\b",
               r"\bclocks?\b", r"\bcalculators?\b", r"\bkeyboards?\b", r"\bcalendars?\b", r"\bspeech bubbles?\b",
               r"\bsheet music\b", r"\bposters?\b", r"\bnewspapers?\b", r"\bdice\b", r"\bcoins?\b", r"\bcards?\b", r"\blabels?\b"]


def load_banned() -> list:
    p = HERE / "vocab.json"
    if p.exists():
        v = json.loads(p.read_text(encoding="utf-8"))
        return sorted((set(DEFAULT_BANNED) | set(v.get("banned_words", []))) - set(v.get("allowed_words", [])))
    return DEFAULT_BANNED


def load_subs(kid: str) -> dict:
    return json.loads((SUBS_DIR / f"{kid}.json").read_text(encoding="utf-8"))


def check_subs(kid: str, meta: dict, errs: list, warns: list, meas, forbidden: list, banned: list) -> dict:
    title, subs = str(meta.get("title") or ""), meta.get("subs") or []
    if not title.strip():
        errs.append("제목이 비어 있음")
    if re.search(r"[0-9]", title):
        warns.append("제목에 숫자(파일 이름은 되지만 읽기 주의)")
    if len(subs) != N_CUTS:
        errs.append(f"자막 컷 수 {len(subs)} ≠ {N_CUTS}")
    if meta.get("box_cuts") != BOX_CUTS:
        errs.append(f"box_cuts 는 {BOX_CUTS}")
    secs, brand_at = [], []
    for i, s in enumerate(subs, 1):
        tag = f"자막 컷 {i}"
        if s.count(" / ") != 1 or s != s.strip() or "|" in s or "\n" in s:
            errs.append(f"{tag}: ' / ' 하나로 두 줄, 앞뒤 공백·'|'·줄바꿈 없이")
        lines = [x.strip() for x in s.split(" / ")]
        for x in lines:
            w = round(meas.width(x))
            if w > pc.WIDTH_ERR:
                errs.append(f"{tag}: 한 줄 폭 {w}px > {pc.WIDTH_ERR}px '{x}'")
            elif w > pc.WIDTH_WARN:
                warns.append(f"{tag}: 한 줄 폭 {w}px 빠듯함 '{x}'")
        n = pc.nonspace(pc.spoken(s))
        if n > pc.CHARS_MAX:
            errs.append(f"{tag}: 대사 {n}자 > {pc.CHARS_MAX}자")
        elif n < pc.CHARS_MIN:
            errs.append(f"{tag}: 대사 {n}자 < {pc.CHARS_MIN}자")
        secs.append(pc.cut_seconds(n, pc.SEC_PER_CHAR))
        for w in forbidden:
            if w in s:
                errs.append(f"{tag}: 금지 표현 '{w}'")
        for w in banned:
            if w in s:
                errs.append(f"{tag}: 8세에게 어려운 말 '{w}'")
        if re.search(r"[0-9]", s):
            errs.append(f"{tag}: 숫자(목소리가 잘못 읽음) — 한글로")
        eng = re.sub(r"StatUpAi|AI", "", s)
        if re.search(r"[A-Za-z]", eng):
            errs.append(f"{tag}: 영문 글자(StatUpAi·AI 말고)")
        if "스탯업" in s or re.search(r"(?i)stat\s*up\s*ai", s.replace(pc.BRAND, "")):
            errs.append(f"{tag}: 서비스 이름은 '{pc.BRAND}' 그대로만")
        if pc.BRAND in s:
            brand_at += [i] * s.count(pc.BRAND)
    if subs:
        if not brand_at or brand_at[0] != 8:
            errs.append(f"StatUpAi 는 컷 8 에서 처음(지금 {brand_at or '없음'})")
        if any(i <= STORY_END for i in brand_at):
            errs.append("컷 1~7(스토리)에 StatUpAi 가 있음")
        if N_CUTS not in brand_at:
            errs.append("컷 10(마케팅 문구)에 StatUpAi 가 없음")
        if len(brand_at) > 3:
            errs.append(f"StatUpAi {len(brand_at)}번(3번 이하)")
        first = next((i for i, s in enumerate(subs, 1) if "양자 구슬" in s), None)
        if first and "큐비트" not in subs[first - 1]:
            errs.append(f"컷 {first}: '양자 구슬'이 처음 나오는 컷에 진짜 이름 '큐비트'가 없음(사용자 12-18)")
        for term in ("중첩", "얽힘", "간섭"):
            at = [i for i, s in enumerate(subs, 1) if term in s]
            if at and at[0] > STORY_END:
                errs.append(f"'{term}' 은 스토리(컷 1~7)에서 먼저 풀어 소개")
        if not subs[0].rstrip().endswith("?"):
            warns.append("컷 1 이 질문(?)으로 끝나지 않음")
    tot = round(sum(secs), 2)
    story = round(sum(secs[:STORY_END]), 2)
    final = round(tot + TAIL + CARD, 2)
    need = round(final * 2 / 3 + RATIO_MARGIN, 2)
    if not TOTAL_LO <= tot <= TOTAL_HI:
        errs.append(f"컷 합 어림 {tot}초 ({TOTAL_LO}~{TOTAL_HI})")
    elif tot > TOTAL_WARN:
        warns.append(f"컷 합 어림 {tot}초 (실측이 늘면 50초를 넘을 수 있음)")
    if story < need:
        errs.append(f"스토리(컷 1~7) 어림 {story}초 < 완성 어림 {final}초의 2/3+여유 {need}초")
    return {"total": tot, "story": story, "final": final, "ratio": round(story / final, 3) if final else 0, "secs": secs}


def check_plans(kid: str, meta: dict, errs: list, warns: list, style: str, forbidden: list):
    try:
        ko = json.loads((KO / f"{kid}.json").read_text(encoding="utf-8"))
        en = json.loads((EN / f"{kid}.json").read_text(encoding="utf-8"))
    except Exception as e:  # noqa: BLE001
        errs.append(f"기획 파일을 못 읽음 {e}")
        return
    for f in (KO / f"{kid}.json", EN / f"{kid}.json"):
        if f.read_bytes().startswith(b"\xef\xbb\xbf"):
            errs.append(f"{f.name}: BOM 있음")
    for name, d in (("한글", ko), ("영문", en)):
        if set(d) - {"title", "image_style", "cuts"}:
            errs.append(f"{name}: 쓰지 않는 칸 {sorted(set(d) - {'title', 'image_style', 'cuts'})}")
        if d.get("title") != meta["title"]:
            errs.append(f"{name} 제목이 자막 파일과 다름")
        if str(d.get("image_style") or "").strip() != style:
            errs.append(f"{name} image_style 이 키트 기본 화풍과 다름")
        cuts = d.get("cuts") or []
        if len(cuts) != len(meta["subs"]):
            errs.append(f"{name} 컷 수 {len(cuts)} ≠ {len(meta['subs'])}")
        for i, (c, s) in enumerate(zip(cuts, meta["subs"]), 1):
            if c.get("subtitle") != s:
                errs.append(f"{name} 컷 {i}: 자막이 자막 파일과 다름")
            sc, mo = (c.get("scene") or "").strip(), (c.get("motion") or "").strip()
            if not sc or not mo:
                errs.append(f"{name} 컷 {i}: 장면·움직임 빔")
                continue
            if "|" in sc + mo or "\n" in sc + mo:
                errs.append(f"{name} 컷 {i}: '|'·줄바꿈")
            for w in forbidden:
                if w in sc or w in mo:
                    warns.append(f"{name} 컷 {i}: 장면·움직임에 금지 표현 '{w}'")
            if name == "영문":
                if HANGUL.search(sc + mo):
                    errs.append(f"영문 컷 {i}: 한글 남음")
                if not 250 <= len(sc) <= 450:
                    errs.append(f"영문 컷 {i}: 장면 {len(sc)}자(250~450)")
                if len(mo) > 260:
                    errs.append(f"영문 컷 {i}: 움직임 {len(mo)}자(260 이하)")
                if not sc.endswith(END):
                    errs.append(f"영문 컷 {i}: 장면 끝 문장 없음")
                if not mo.startswith(MOTION_START):
                    errs.append(f"영문 컷 {i}: 움직임이 '{MOTION_START}' 로 시작하지 않음")
                low_sc = sc.replace(END, "").lower()
                low_mo = mo[len(MOTION_START):].lower() if mo.startswith(MOTION_START) else mo.lower()
                for rx in SCENE_PEOPLE:
                    if re.search(rx, low_sc):
                        errs.append(f"영문 컷 {i}: 장면에 사람·손으로 읽히는 말 /{rx}/")
                for rx in SCENE_FLAME:
                    if re.search(rx, low_sc + " " + low_mo):
                        warns.append(f"영문 컷 {i}: 가늘고 빛나는 막대·관은 영상에서 촛불·불꽃이 되기 쉬움 /{rx}/ → 낮고 넓은 둥근 블록·구슬로")
                for rx in SCENE_TEXTY:
                    if re.search(rx, low_sc):
                        warns.append(f"영문 컷 {i}: 장면에 글자가 찍히기 쉬운 소품 /{rx}/")
                for rx in MOTION_BAD:
                    if re.search(rx, low_mo):
                        errs.append(f"영문 컷 {i}: 움직임에 손·새 물체를 부르기 쉬운 말 /{rx}/")
                has_box = "analysis box" in sc.lower()
                if has_box and i not in BOX_CUTS:
                    errs.append(f"영문 컷 {i}: StatUpAi 상자는 컷 {BOX_CUTS} 에서만")
                if has_box and BOX not in sc:
                    errs.append(f"영문 컷 {i}: 상자 공통 문구가 다름")
                if i in BOX_CUTS and not has_box:
                    errs.append(f"영문 컷 {i}: 장점·문구 컷인데 StatUpAi 상자가 없음")
            else:
                if len(sc) > 130:
                    errs.append(f"한글 컷 {i}: 장면 {len(sc)}자(130 이하)")
                if len(mo) > 80:
                    errs.append(f"한글 컷 {i}: 움직임 {len(mo)}자(80 이하)")
                if not mo.startswith("카메라 고정"):
                    warns.append(f"한글 컷 {i}: 움직임이 '카메라 고정' 으로 시작하지 않음")
                hits = pc.people_hits(sc + " " + mo)
                if hits:
                    warns.append(f"한글 컷 {i}: 사람 낱말 {hits}")


def run(kid: str, subs_only: bool, mark: bool) -> int:
    errs, warns = [], []
    try:
        meta = load_subs(kid)
    except Exception as e:  # noqa: BLE001
        print(f"[오류] {kid}: 자막 파일을 못 읽음 {e}")
        return 1
    meas = pc.Measure()
    forbidden = pc.load_forbidden(KIT_DIR)
    info = check_subs(kid, meta, errs, warns, meas, forbidden, load_banned())
    if not subs_only:
        check_plans(kid, meta, errs, warns, pc.load_default_style(KIT_DIR), forbidden)
    for e in errs:
        print(f"[오류] {kid} {e}")
    for w in warns:
        print(f"[주의] {kid} {w}")
    print(f"{kid}: 오류 {len(errs)}, 주의 {len(warns)} | 컷 합 어림 {info['total']}초, 스토리 {info['story']}초, "
          f"완성 어림 {info['final']}초, 스토리 비율 {info['ratio']} | 컷별 {info['secs']}")
    if mark and not subs_only:
        READY.mkdir(exist_ok=True)
        ok = READY / f"{kid}.ok"
        if errs:
            ok.unlink(missing_ok=True)
        else:
            ok.write_text(json.dumps(info, ensure_ascii=False), encoding="utf-8")
            print(f"{kid}: 준비 표시 남김 ({ok.as_posix()})")
    return 1 if errs else 0


if __name__ == "__main__":
    args = [x for x in sys.argv[1:] if not x.startswith("--")]
    subs_only, mark = "--subs" in sys.argv, "--mark" in sys.argv
    ids = args or sorted(p.stem for p in SUBS_DIR.glob("j*.json"))
    bad = sum(run(k, subs_only, mark) for k in ids)
    print(f"합계: {len(ids)}편 중 오류 있는 편 {bad}")
    sys.exit(1 if bad else 0)
