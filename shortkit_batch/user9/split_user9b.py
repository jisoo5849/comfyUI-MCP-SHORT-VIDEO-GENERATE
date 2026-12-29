"""12-20 추가 3편(양자 시뮬레이션.txt)(Downloads\\슈뢰딩거의 고양이.txt)을 글자 그대로 키트 컷으로 나눈다(2판).
- 번호(1. 2.)와 보이지 않는 글자(U+200B)만 뺀다. 나머지 글자·문장부호·띄어쓰기는 그대로.
- 원문 ' / ' 는 줄바꿈 자리. 화면 폭(720px, 글자 42px) 안에 들게 한 줄을 MAXW 글자 폭 이하로, 줄 길이를 고르게 띄어쓰기에서 나눈다(쉼표 뒤를 먼저).
- 한 컷은 두 줄까지. 원문 한 줄(문장)을 넘어 섞는 것은 컷이 24개(워크플로 컷 칸)를 넘을 때만, 구절을 컷 사이에서 끊는 것은 되도록 피한다.
- 결과: user9/subs.json {vNN: {title, subs:[...]}}. 원문과 글자가 같은지 스스로 검사한다.
"""
import json, re, sys
from pathlib import Path
SRC = Path(r"C:/Users/shj04/Downloads/슈뢰딩거의 고양이.txt")
OUT = Path(__file__).resolve().parent / "subs.json"
MAXW = float(sys.argv[1]) if len(sys.argv) > 1 else 16.0
MAX_CUTS = 24

def w(ch):
    if ch == " ": return 0.3
    if re.match(r"[가-힣ㄱ-ㅎㅏ-ㅣ一-龥“”‘’]", ch): return 1.0
    if ch in ",.?!'\"()·:;~-": return 0.35
    if ch.isupper(): return 0.65
    return 0.55

def width(s): return sum(w(c) for c in s)

def wrap(seg):
    words = seg.split(" "); n = len(words)
    best = [None] * (n + 1); best[n] = (0, [])
    for i in range(n - 1, -1, -1):
        for j in range(i + 1, n + 1):
            line = " ".join(words[i:j])
            if width(line) > MAXW and j > i + 1: break
            if best[j] is None: continue
            cost = 1000 + (MAXW - width(line)) ** 2 - (25 if j < n and re.search(r"[,.?!]$", words[j - 1]) else 0)
            if j < n and len(words[j - 1]) == 1: cost += 60          # 한 글자 낱말(내·그·이·수)로 줄을 끝내지 않음
            c = cost + best[j][0]
            if best[i] is None or c < best[i][0]:
                best[i] = (c, [line] + best[j][1])
    return best[0][1]

SRC = Path(r"C:/Users/shj04/Downloads/양자 시뮬레이션.txt")
eps, cur = [], None
for raw in SRC.read_text(encoding="utf-8").splitlines():
    s = raw.replace("\u200b", "").replace("\ufeff", "").strip()
    if not s:
        cur = None; continue
    if cur is None:
        cur = {"title": s, "lines": []}; eps.append(cur); continue
    cur["lines"].append(re.sub(r"^\d+\.\s*", "", s))

def plan_cuts(ep):
    # 줄 목록: (글, 원문줄 번호, 구절 번호, 구절의 마지막 줄인가)
    L = []
    for li, line in enumerate(ep["lines"]):
        for si, sg in enumerate(x.strip() for x in line.split(" / ")):
            ws = wrap(sg)
            for k, t in enumerate(ws):
                L.append((t, li, si, k == len(ws) - 1))
    n = len(L)
    INF = float("inf")
    # dp[i][k] = 줄 i개를 컷 k개로 덮는 최소 벌점
    dp = [[INF] * (n + 1) for _ in range(n + 1)]; bk = [[None] * (n + 1) for _ in range(n + 1)]
    dp[0][0] = 0
    for i in range(n):
        for k in range(n):
            if dp[i][k] == INF: continue
            for size in (1, 2):
                j = i + size
                if j > n: continue
                pen = 5
                if size == 2 and L[i][1] != L[i + 1][1]: pen += 100          # 두 문장을 한 컷에
                if not L[j - 1][3]: pen += 30                                  # 구절을 컷 사이에서 끊음
                if dp[i][k] + pen < dp[j][k + 1]:
                    dp[j][k + 1] = dp[i][k] + pen; bk[j][k + 1] = i
    k = min((kk for kk in range(1, min(n, MAX_CUTS) + 1) if dp[n][kk] < INF), key=lambda kk: dp[n][kk])
    cuts, j = [], n
    while j > 0:
        i = bk[j][k]; cuts.append(" / ".join(t for t, *_ in L[i:j])); j, k = i, k - 1
    cuts.reverse()
    cross = sum(1 for c in cuts if False)
    return cuts, L

data, bad, report = {}, [], []
for n, ep in enumerate(eps, 1):
    sid = f"v{n+9:02d}"
    subs, L = plan_cuts(ep)
    back = " ".join(x.replace(" / ", " ") for x in subs)
    orig = " ".join(l.replace(" / ", " ") for l in ep["lines"])
    if back != orig: bad.append(sid)
    data[sid] = {"title": ep["title"], "subs": subs}
    mx = max(width(l) for s in subs for l in s.split(" / "))
    report.append(f"{sid} {ep['title'][:12]:<12} 원문 {len(ep['lines'])}줄 → 컷 {len(subs)} (가장 긴 줄 폭 {mx:.1f})")
if "--dry" not in sys.argv:
    old = json.loads(OUT.read_text(encoding="utf-8")); old.update(data)
    OUT.write_text(json.dumps(old, ensure_ascii=False, indent=1), encoding="utf-8")
print("\n".join(report)); print("글자 불일치:", bad or "없음", "| 한 줄 폭 상한", MAXW, "| 컷 상한", MAX_CUTS)
