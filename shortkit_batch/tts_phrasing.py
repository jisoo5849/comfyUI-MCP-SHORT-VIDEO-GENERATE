"""띄어읽기 판정(12-21 사용자: "TTS 음성이 띄어읽기 할 때 이상한 부분에서 끊어 읽는 경우가 있어 고쳐 주고 앞으로 나올 영상에 적용").

원인(12-21 조사): 키트는 자막 두 줄을 띄어쓰기 하나로 이어 TTS(Qwen3-TTS 1.7B, Sohee, temperature 0.9)에 넘긴다.
어디서 쉴지는 모델이 시드마다 무작위로 정하고, 컷 번호마다 시드가 같아(7000+컷) 같은 꼴의 문장은 편마다 같은 데서 끊는다.
만든 6편에서 본 어색한 쉼: 꾸미는 말 뒤('붙일 ⏸ 양자', '교묘한 ⏸ 암호와'), 복합 명사 안('탐지 ⏸ 정확도', '기존 ⏸ AI가'),
이음 조사 뒤('보안과 ⏸ 금융'), '~와 ⏸ 같죠', 가운뎃점('시장 ⏸ 트렌드').

이 모듈이 하는 일
- classify(text): 어절 사이마다 쉬어도 되는지 N(자연스러움)·M(애매)·B(쉬면 어색) 로 가른다(kiwipiepy 형태소 분석).
- analyze(flac, text): 음성의 말 중간 무음(ffmpeg silencedetect)을 받아쓰기(faster-whisper) 글자 시각으로 대본 어절 사이에 놓고,
  그 자리의 N/M/B 와 쉰 길이로 점수(작을수록 좋음)를 매긴다. 'ㄸ·ㅌ' 같은 자음 앞의 짧은 무음(입 닫는 소리)은 쉼으로 치지 않는다.
- best_split(text, width, maxw): 자막 두 줄을 말의 마디(N)에서 나눈다(두 줄 모두 maxw 이하).
돌리는 파이썬: D:/Sam_261006/venvs/whisper (faster-whisper·kiwipiepy 설치, 키트 sec_env 는 건드리지 않음)
"""
import difflib
import json
import re
import subprocess
from pathlib import Path

KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")

# 문장 첫머리 이음말(띄어쓰기 빼고 비교). 이 말 뒤의 쉼은 자연스럽다.
LEAD = {"그래서", "하지만", "그러나", "그런데", "반면", "반면에", "이어서", "나아가", "게다가", "또", "또한", "즉", "다만", "결국",
        "덕분에", "그덕분에", "이처럼", "이렇게", "이제", "사실", "실제로", "마침", "마침내", "드디어", "오늘날", "요즘", "지금", "이럴때",
        "그결과", "이때문에", "그래서인지", "따라서", "그러니", "그럼", "그러면", "예를들어", "이를테면", "무엇보다", "특히", "물론",
        "한편", "아쉽게도", "놀랍게도", "다행히", "그리고", "바로", "만약", "혹시", "처음엔", "그렇다면", "이때"}
# 문장 안 어디서든 뒤에서 쉬어도 되는 문장 부사
SENT_ADV = {"사실", "실제로", "결국", "이제", "이미", "마침내", "드디어", "물론", "특히", "이처럼", "게다가", "나아가", "또한", "즉",
            "다만", "덕분에", "오늘날", "요즘", "아쉽게도", "놀랍게도", "다행히", "한편", "반면"}
POSN = {"속", "때", "중", "후", "전", "간", "위", "앞", "뒤", "밖", "안", "곳", "등", "내", "외", "끝", "쪽", "편", "측", "뿐"}  # 말을 끝맺는 자리·때 명사
DEGREE = {"가장", "훨씬", "아주", "매우", "정말", "너무", "무척", "제일", "더욱", "조금", "약간", "거의", "꽤", "참", "몹시"}  # 뒷말을 꾸미는 정도 부사
NOUN_L = {"NNG", "NNP", "NNB", "NR", "NP", "SL", "SN", "SH", "XSN"}
NOUN_R = {"NNG", "NNP", "NNB", "NR", "NP", "SL", "SN", "SH", "XPN"}
PUNCT_END = set(",.?!…:;")
QUOTES = set("\"'“”‘’「」『』")
_kiwi = None
_whisper = None


def kiwi():
    global _kiwi
    if _kiwi is None:
        from kiwipiepy import Kiwi
        _kiwi = Kiwi()
    return _kiwi


def _tag(t):
    return t.tag.split("-")[0]


def _verbal_rel(rc) -> bool:
    """오른 어절이 동사 + 관형형 어미(놓치는·예측하는)면 왼쪽 주어·목적어가 그 동사의 것일 수 있음(관형절) → 애매.
    형용사 꾸밈말(놀라운·교묘한·정확한)이면 왼쪽 말은 문장 전체의 주어·목적어 → 쉬어도 자연스러움."""
    return bool(rc) and _tag(rc[-1]) == "ETM" and any(_tag(t) in ("VV", "XSV") for t in rc[:-1])


def classify(text: str) -> list:
    """어절 i 와 i+1 사이마다 (등급, 까닭). 등급 N: 쉬어도 자연스러움, M: 애매(짧으면 괜찮음), B: 쉬면 어색함."""
    ws = [(m.start(), m.end(), m.group()) for m in re.finditer(r"\S+", text)]
    per = [[] for _ in ws]
    for t in kiwi().tokenize(text):
        for i, (s, e, _) in enumerate(ws):
            if s <= t.start < e:
                per[i].append(t)
                break
    core = [[t for t in p if not _tag(t).startswith("S") or _tag(t) in ("SL", "SN", "SH")] for p in per]
    term_inside, open_i = set(), None   # 따옴표로 묶인 3어절 이하 이름('이중 슬릿 실험') 안쪽 경계
    for idx, (_, _, w) in enumerate(ws):
        if sum(w.count(q) for q in QUOTES) % 2:
            if open_i is None:
                open_i = idx
            else:
                if idx - open_i + 1 <= 3:
                    term_inside.update(range(open_i, idx))
                open_i = None
    out, s0 = [], 0
    for i in range(len(ws) - 1):
        L, R = ws[i][2], ws[i + 1][2]
        lc, rc = core[i], core[i + 1]
        lt, rt = (lc[-1] if lc else None), (rc[0] if rc else None)
        rlast = rc[-1] if rc else None
        lead = re.sub(r"[^0-9A-Za-z가-힣]", "", "".join(w for _, _, w in ws[s0:i + 1]))
        lw = re.sub(r"[^0-9A-Za-z가-힣]", "", L)
        Lc = L.rstrip("".join(QUOTES))
        if Lc and Lc[-1] in PUNCT_END:
            r = ("N", "문장부호 뒤")
        elif i in term_inside:
            r = ("B", "따옴표 속 이름 안")
        elif lead in LEAD:
            r = ("N", "첫머리 이음말 뒤")
        elif lw in SENT_ADV:
            r = ("N", "문장 부사 뒤")
        elif lt is None or rt is None:
            r = ("M", "분석 못 함")
        elif _tag(rt) == "VX":
            r = ("B", "보조 용언 앞(~해 ⏸ 줍니다)")
        elif R == "한" and lw.endswith("만"):
            r = ("B", "'~만 한' 사이(하나만 ⏸ 한)")
        elif len(re.sub(r"[^가-힣]", "", R)) == 1 and _tag(rt) in ("VV", "VA") and _tag(rlast) in ("EC", "EF"):
            r = ("B", "짧은 서술어 앞(오차가 ⏸ 커)")
        elif _tag(lt) == "ETM":
            r = ("M", "'~이 아닌' 뒤") if lw.endswith("아닌") else \
                ("B", "꾸밈말 둘 사이(낳는 ⏸ 유명한)") if _tag(rlast) == "ETM" else ("B", "꾸미는 말 뒤(~한 ⏸ 무엇)")
        elif _tag(lt) == "JKG":
            r = ("B", "'~의' 뒤")
        elif _tag(lt) == "MM":
            r = ("B", "관형사 뒤(그 ⏸ 결과)")
        elif _tag(lt) == "JC":
            r = ("B", "이음 조사 뒤(보안과 ⏸ 금융)")
        elif _tag(lt) == "NNB" and rt.form in ("있", "없"):
            r = ("B", "'수 ⏸ 있다' 사이")
        elif _tag(lt) in ("NR", "SN") and _tag(rt) == "NNB":
            r = ("B", "수와 단위 사이(362만 ⏸ 가지)")
        elif _tag(rt) == "VA" and rt.form.startswith("같") and _tag(lt) in NOUN_L:
            r = ("B", "'~ 같은' 앞(어닐링 ⏸ 같은)")
        elif _tag(lt) in NOUN_L and _tag(rt) in NOUN_R:
            if lw in POSN:
                r = ("N", "자리·때 말 뒤(조건 속 ⏸ 최적의)")
            elif len(lw) == 1:
                r = ("B", "한 글자 명사 뒤(구 ⏸ 표면)")
            else:
                r = ("B", "명사 사이(탐지 ⏸ 정확도)")
        elif _tag(lt) == "JKB" and lt.form in ("와", "과") and rt.form.startswith("같"):
            r = ("B", "'~와 ⏸ 같다' 사이")
        elif any(_tag(t) == "ETN" for t in lc):
            r = ("M", "'~기는' 뒤")
        elif _tag(lt) in ("JKS", "JX", "JKC"):
            r = ("M", "관형절 속 주어 뒤") if _verbal_rel(rc) else ("N", "주어·주제 뒤")
        elif _tag(lt) == "JKO":
            r = ("M", "관형절 속 목적어 뒤") if _verbal_rel(rc) else ("N", "목적어 뒤")
        elif _tag(lt) == "JKB":
            r = ("M", "관형절 속 부사어 뒤") if _verbal_rel(rc) else ("N", "부사어 뒤")
        elif _tag(lt) == "JKQ":
            r = ("M", "인용 '~고' 뒤")
        elif _tag(lt) == "EC":
            r = ("N", "절 끝 뒤")
        elif _tag(lt) in ("MAJ", "EF"):
            r = ("N", "접속 부사·문장 끝 뒤")
        elif _tag(lt) == "MAG":
            r = ("M", "꾸미는 부사 뒤(더 ⏸ 정확한)") if (len(lw) == 1 or lw in DEGREE) else ("M", "부사와 꾸밈받는 말 사이")
        else:
            r = ("M", "기타")
        out.append(r)
        if Lc and Lc[-1] in ".?!":
            s0 = i + 1
    return out


# ── 소리 분석 ──────────────────────────────────────────────

def key_of(s: str) -> str:
    s = s.lower()
    s = re.sub(r"stat\s*up\s*ai", "스탯업에이아이", s)
    s = re.sub(r"(?<![a-z])ai(?![a-z])", "에이아이", s)
    return re.sub(r"[^0-9a-z가-힣]", "", s)


def _hangul(ch):
    o = ord(ch) - 0xAC00
    return (o // 588, o % 28) if 0 <= o < 11172 else None


def allowance(left_word: str, right_word: str) -> float:
    """자음 때문에 생기는 짧은 무음(쉼 아님): 다음 어절 첫소리 된소리·거센소리·예사소리, 앞 어절 끝 받침이 막힘소리."""
    a = 0.0
    r = next((_hangul(c) for c in right_word if _hangul(c)), None)
    if r:
        cho = r[0]
        a += 0.13 if cho in (1, 4, 8, 13) else 0.11 if cho in (14, 15, 16, 17) else 0.08 if cho == 10 else \
            0.07 if cho in (0, 3, 7, 12) else 0.05 if cho == 9 else 0.0
    l = next((_hangul(c) for c in reversed(left_word) if _hangul(c)), None)
    if l and l[1] in (1, 2, 3, 7, 17, 18, 19, 20, 22, 23, 24, 25, 26):
        a += 0.04
    return a


def silences(flac: Path, noise="-38dB", d=0.10):
    err = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(flac), "-af", f"silencedetect=n={noise}:d={d}", "-f", "null", "-"],
                         capture_output=True, text=True, encoding="utf-8", errors="replace").stderr
    st = [max(0.0, float(x)) for x in re.findall(r"silence_start: (-?[0-9.]+)", err)]
    en = [float(x) for x in re.findall(r"silence_end: ([0-9.]+)", err)]
    h, m, s = re.search(r"Duration: (\d+):(\d+):([0-9.]+)", err).groups()
    dur = int(h) * 3600 + int(m) * 60 + float(s)
    return list(zip(st, en + [dur] * (len(st) - len(en)))), dur


def whisper_words(flac: Path):
    global _whisper
    if _whisper is None:
        from faster_whisper import WhisperModel
        _whisper = WhisperModel("medium", device="cpu", compute_type="int8")
    segs, _ = _whisper.transcribe(str(flac), language="ko", word_timestamps=True, vad_filter=False, beam_size=5)
    return [{"w": w.word.strip(), "s": w.start, "e": w.end} for sg in segs for w in sg.words]


def analyze(flac: Path, text: str, cls=None) -> dict:
    """text: 이 음성이 읽은 대사(띄어쓰기 = 어절). 돌려줌: cost(작을수록 좋음)·pauses·heard·sim·dur."""
    ws = text.split()
    cls = cls if cls is not None else classify(text)
    ref, own = [], []
    for ei, w in enumerate(ws):
        k = key_of(w)
        dots = {len(key_of(w[:j])) for j, ch in enumerate(w) if ch in "·ㆍ"}
        for j, ch in enumerate(k):
            ref.append(ch)
            own.append((ei, j, j in dots))
    hw = whisper_words(flac)
    hyp, ht = [], []
    for w in hw:
        k = key_of(w["w"])
        for j, ch in enumerate(k):
            hyp.append(ch)
            ht.append(w["s"] + (w["e"] - w["s"]) * j / max(len(k), 1))
    sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
    r2h = {}
    for a, b, size in sm.get_matching_blocks():
        for t in range(size):
            r2h[a + t] = b + t
    # 경계마다 '다음 말이 시작한 시각' 추정: 어절 첫 글자(못 맞췄으면 앞 세 글자 안의 맞춘 글자 - 글자당 0.09초)
    def start_of(r_idx):
        for r in r_idx[:3]:
            if r in r2h:
                return ht[r2h[r]] - (r - r_idx[0]) * 0.09
        return None
    bounds = []   # (추정 시각, 어절 번호, 가운뎃점 여부)
    for ei in range(1, len(ws)):
        bounds.append([start_of([r for r, o in enumerate(own) if o[0] == ei]), ei, False])
    for r, (ei, pos, at_dot) in enumerate(own):
        if at_dot and pos > 0:
            bounds.append([start_of([r]), ei, True])
    known = sorted((t, i) for i, (t, _, _) in enumerate(bounds) if t is not None)
    for bd in bounds:   # 못 찾은 경계는 앞뒤 아는 경계 사이 가운데
        if bd[0] is None and known:
            prev = [t for t, i in known if bounds[i][1] < bd[1]]
            nxt = [t for t, i in known if bounds[i][1] > bd[1]]
            if prev and nxt:
                bd[0] = (prev[-1] + nxt[0]) / 2
    sil, dur = silences(flac)
    pauses = []
    for a, b in sil:
        if a <= 0.03 or b >= dur - 0.03:
            continue
        near = [(abs(t - b), ei, dot) for t, ei, dot in bounds if t is not None]
        if not near:
            continue
        dist, ei, dot = min(near)
        if dist > 0.4:
            continue
        if dot:
            c, why, eff, where = "M", "가운뎃점", b - a, f"{ws[ei]}(·)"
        else:
            c, why = cls[ei - 1]
            eff = (b - a) - allowance(ws[ei - 1], ws[ei])
            where = f"{ws[ei - 1]} ⏸ {ws[ei]}"
        if eff < 0.07:
            continue
        pauses.append({"at": ei, "pos": 1 if dot else 0, "sec": round(b - a, 2), "eff": round(eff, 2), "cls": c, "why": why,
                       "where": where})
    cost = 0.0
    for p in pauses:
        e = p["eff"]
        cost += max(0.0, e - 0.55) * 5 if p["cls"] == "N" else (1 + e * 5) if p["cls"] == "M" else (5 + e * 20)
    rk, hk = "".join(ref), "".join(hyp)
    sim = difflib.SequenceMatcher(None, rk, hk, autojunk=False).ratio()
    cost += (1 - sim) * 25
    if rk[-2:] != hk[-2:]:
        cost += 3
    marks = {p["at"]: p for p in pauses if p["pos"] == 0}
    heard = " ".join((f"⏸{marks[i]['eff']:.2f}{'!' if marks[i]['cls'] == 'B' else '?' if marks[i]['cls'] == 'M' else ''} " if i in marks else "") + w
                     for i, w in enumerate(ws))
    return {"cost": round(cost, 2), "pauses": pauses, "sim": round(sim, 3), "dur": round(dur, 2), "heard": heard,
            "asr": " ".join(w["w"] for w in hw), "bad": sum(1 for p in pauses if p["cls"] == "B"),
            "mid": sum(1 for p in pauses if p["cls"] == "M" and p["eff"] > 0.25)}


# ── 팀원전달 방식 자막 덩어리(phrases) ──────────────────────

def team_width(p: str) -> float:
    """팀원전달 자막_방식_정리.md·burn_subs.py 와 같은 폭: 한글 1, 영문·숫자 0.6, 띄어쓰기·문장부호 0.3."""
    return sum(1 if "가" <= ch <= "힣" else 0.6 if ch.isalnum() else 0.3 for ch in p)


STRONG = ("꾸미는 말", "'~의'", "관형사", "보조 용언", "'수 ⏸ 있다'", "'~와 ⏸ 같다'", "'~만 한'", "수와 단위", "'~ 같은'",
          "한 글자 명사")


def split_cost(c) -> float:
    """화면 덩어리를 이 자리에서 나눌 때의 값. 팀원 문서: 쉼표·물음표 뒤가 가장 좋고, 꾸미는 말과 꾸밈받는 말·'~할 수 / 있어요'는 떼지 않음.
    명사끼리·이음 조사 뒤(보안과 / 금융)는 목소리에선 어색해도 화면에선 덜 나쁨."""
    grade, why = c
    if why.startswith("따옴표 속"):
        return 40
    if grade == "N":
        return -5 if why == "문장부호 뒤" else 0
    if grade == "M":
        if why.startswith("꾸미는 부사"):   # '그 결과 더 / 정확한' 처럼 꾸미는 부사만 떨어짐
            return 20
        return 0 if why.startswith("인용") else 6   # '…한다"고 / 했죠' 는 화면에선 자연스러운 마디
    return 30 if why.startswith(STRONG) else 12


def phrases_for(text: str, maxw: float = 11.0, max_n: int = 4, hard: float = 12.5) -> list:
    """한 컷 대사를 화면에 한 번에 하나씩 보일 덩어리로 나눈다(팀원전달 규칙).
    - 덩어리 폭 maxw 이하(문서: 11), 한 컷 1~max_n 개(보통 3개)
    - 뜻이 끊기는 자리(N)에서 나누고, 꾸미는 말과 꾸밈받는 말처럼 붙어 다니는 말(B)은 떼지 않음
    - 너무 짧은 덩어리(폭 4 미만)는 피함, 컷 끝 마침표는 화면에 쓰지 않음(쉼표·물음표는 둠)"""
    t = re.sub(r"\s*/\s*", " ", text).strip()
    if t.endswith("."):
        t = t[:-1]
    words = t.split(" ")
    cls = classify(t)
    n = len(words)
    INF = float("inf")

    def ccost(i, j):
        w = team_width(" ".join(words[i:j + 1]))
        if w > hard:
            return INF
        short = 0 if w >= 4 else (4 if j == n - 1 else 10)   # 컷 끝 덩어리는 컷이 끝날 때까지 보여 덜 짧음
        over = 0 if w <= maxw else 15 + 10 * (w - maxw)      # 문서 2번 장치(넘치면 그 덩어리만 글자 줄임)는 꾸밈말을 떼야 할 때만
        return short + over + 0.15 * (w - 7.5) ** 2

    dp = [[INF] * (max_n + 1) for _ in range(n + 1)]
    back = [[None] * (max_n + 1) for _ in range(n + 1)]
    dp[0][0] = 0.0
    for j in range(1, n + 1):
        for k in range(1, max_n + 1):
            for i in range(j):
                if dp[i][k - 1] == INF:
                    continue
                c = ccost(i, j - 1)
                if c == INF:
                    continue
                bc = 0 if i == 0 else split_cost(cls[i - 1])
                v = dp[i][k - 1] + bc + c
                if v < dp[j][k]:
                    dp[j][k], back[j][k] = v, i
    k = min(range(1, max_n + 1), key=lambda k: dp[n][k])
    if dp[n][k] == INF:
        raise ValueError(f"덩어리로 못 나눔(폭 {maxw} 초과 낱말): {text}")
    out, j = [], n
    while j > 0:
        i = back[j][k]
        out.append(" ".join(words[i:j]))
        j, k = i, k - 1
    return out[::-1]


# ── 자막 두 줄 나누기 ───────────────────────────────────────

def best_split(text: str, width, maxw: float) -> str:
    """두 줄 모두 maxw 이하인 자리 가운데, 말의 마디(N) > 애매(M) > 어색(B) 순으로, 그다음 두 줄 길이가 비슷한 자리."""
    words = text.split(" ")
    cls = classify(text)
    best = None
    for k in range(1, len(words)):
        a, b = " ".join(words[:k]), " ".join(words[k:])
        wa, wb = width(a), width(b)
        if wa > maxw or wb > maxw:
            continue
        c = cls[k - 1][0]
        cost = {"N": 0, "M": 8, "B": 20}[c] + abs(wa - wb) * 0.6 + (6 if len(words[k - 1]) == 1 else 0)
        if best is None or cost < best[0]:
            best = (cost, f"{a} / {b}", c)
    if best is None:
        raise ValueError(f"두 줄에 안 들어감: {text}")
    return best[1]


if __name__ == "__main__":
    import sys
    for s in sys.argv[1:]:
        ws = s.split()
        print(" ".join(f"{w} [{c}:{why}]" for w, (c, why) in zip(ws, classify(s) + [("", "")])))
