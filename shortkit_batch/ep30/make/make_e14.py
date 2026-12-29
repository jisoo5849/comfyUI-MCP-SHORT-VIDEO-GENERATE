"""e14 EP.14 배달 기사의 최단 경로 — scene/motion 기획 생성 (영문판 + 한글판)."""
import json
from pathlib import Path

ID = "e14"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
KIT = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[ID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[ID]["image_style"]

END = "No numbers, letters, or labels anywhere."
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
L = "The camera remains locked off. Nothing enters the frame."
H = "then everything holds still."

# recurring props (identical words every time)
TOWN = "a dark miniature city-block model on a wooden table"
MARK = "six small glowing orange dome markers"
VAN = "a tiny parked empty white delivery van model"
WEB = "a dense tangled web of thin glowing blue and gold lines"
ROUTE = "one smooth bright golden route line"
QB = "a transparent glass sphere with a small golden arrow inside"
NIGHT = "An office desk late at night, lit by one small desk lamp."
TANGLE = "a slim monitor glows soft coral-red with dense tangled abstract wavy shapes that cannot be read"


def cap(s):
    return s[0].upper() + s[1:]


scenes = [
    f"A dark room at night. In the upper middle sits {TOWN}, its tiny windows glowing warm, with {MARK} on its rooftops. "
    f"{cap(VAN)} sits at one street corner, and a single faint thin blue line waits beside it, ready to choose a way. {END}",

    f"The same {TOWN[2:]}, seen from a little higher. Between the {MARK[0:]}, {WEB} spreads across every street at once, "
    f"crossing and looping over the rooftops. {cap(VAN)} sits at one street corner. {END}",

    f"A dim data center. Rows of tall server racks recede into the distance, their small status lights all glowing soft "
    f"coral-red. In the upper middle in front of them, a large transparent glass panel holds one ring of coral-red light, "
    f"frozen far from full. {END}",

    f"A deep navy space above {TOWN}. From one of the {MARK} in the upper middle, thin glowing coral-red lines branch upward, "
    f"each line branching again and again into a wider and wider fan of light, like a tree that keeps growing. {END}",

    f"{cap(TOWN)}, seen from above. The tangled lines have faded to a faint blue haze, and {ROUTE} now links the {MARK} "
    f"in one clean loop. {cap(QB)} rests at the corner of the table, glowing blue and gold. {END}",

    f"{NIGHT} In the upper middle {TANGLE}. Beside it rest {VAN} and a small corner piece of the dark miniature city-block "
    f"model, and an empty office chair is pushed back from the desk. {END}",

    f"A bright tidy white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor glows with wordless "
    f"colored rounded blocks stacking into a neat flowchart. In front rests {VAN}. {END}",

    f"Soft navy light over {TOWN}. In the upper middle beside it stands {BOX}. Across the model, {ROUTE} glows between "
    f"the {MARK}. {END}",

    f"A sunlit startup office. In the upper middle a wall monitor glows with one smooth curve rising steeply to a bright peak. "
    f"Below it on the desk rests a smartphone whose screen glows with wordless rounded map blocks and one golden line, "
    f"next to {VAN}. {END}",

    f"Soft navy light over {TOWN}, where {ROUTE} links the orange markers. In the upper middle stands {BOX}, beside "
    f"a small desktop computer with a blank softly glowing screen. {END}",
]

motions = [
    f"{L} The six orange markers glow one after another and the thin blue line shimmers softly, {H}",
    f"{L} The tangled lines flicker and brighten across the rooftops while the orange markers pulse, {H}",
    f"{L} The coral-red status lights blink slowly and the frozen ring on the glass panel pulses dimly, {H}",
    f"{L} The branching coral-red lines glow brighter from the bottom up, level after level, {H}",
    f"{L} The golden route brightens along its loop while the faint blue haze fades further, {H}",
    f"{L} The tangled shapes on the monitor flicker faintly in coral-red and the desk lamp light dims a little, {H}",
    f"{L} The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, {H}",
    f"{L} The golden route glides smoothly to a new path between the markers and the analysis box glows softly mint-green, {H}",
    f"{L} The rising curve glows brighter at its peak and the golden line on the phone shimmers, {H}",
    f"{L} The golden route glows brighter around its loop and the analysis box glows mint-green once, {H}",
]

scenes_ko = [
    "밤의 어두운 방, 나무 탁자 위 어두운 미니어처 도시 블록 모형, 지붕 위 주황빛 표시 6개, 길모퉁이에 빈 흰 배달 밴 모형과 가는 푸른 선 하나",
    "같은 도시 모형을 조금 위에서, 주황 표시들 사이로 푸른·금빛 가는 선이 모든 길에 한꺼번에 거미줄처럼 얽힘(경우의 수 폭발)",
    "어두운 데이터센터, 서버 랙 상태등이 모두 산호빛, 앞 투명 유리판에 한참 덜 찬 채 멈춘 산호빛 고리",
    "도시 모형 위 남색 공간, 주황 표시 하나에서 산호빛 선이 갈래마다 또 갈라져 점점 넓게 뻗는 나무처럼 폭증",
    "위에서 본 도시 모형, 얽힌 선은 옅은 푸른 안개로 사라지고 금빛 경로 하나가 주황 표시 6개를 한 고리로 이음, 구석에 유리 구슬",
    "늦은 밤 사무실 책상, 산호빛 모니터에 알 수 없는 뒤엉킨 물결 모양, 옆에 배달 밴 모형과 도시 모형 조각, 뒤로 밀린 빈 의자",
    "밝은 흰 책상 위 민트빛 흰 분석 상자, 옆 모니터에 글자 없는 색 블록이 흐름도로 쌓임, 앞에 배달 밴 모형",
    "남색 빛 속 도시 모형 옆에 민트빛 분석 상자, 모형 위 금빛 경로가 주황 표시들 사이를 이음(실시간 경로)",
    "햇살 드는 스타트업 사무실, 벽 모니터에 가파르게 오르는 곡선, 책상 위 스마트폰에 글자 없는 지도 블록과 금빛 선, 옆 배달 밴 모형",
    "남색 빛 속 금빛 경로가 이어진 도시 모형, 앞에 민트빛 분석 상자와 빈 화면이 은은한 작은 데스크톱",
]
motions_ko = [
    "주황 표시가 하나씩 차례로 빛나고 푸른 선이 은은히 일렁임",
    "얽힌 선들이 지붕 위에서 깜빡이며 밝아지고 주황 표시가 맥박침",
    "산호빛 상태등이 천천히 깜빡이고 멈춘 고리가 흐리게 맥박침",
    "갈라지는 산호빛 선이 아래에서 위로 층층이 밝아짐",
    "금빛 경로가 고리를 따라 밝아지고 푸른 안개가 더 옅어짐",
    "모니터의 뒤엉킨 모양이 산호빛으로 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛",
    "금빛 경로가 새 길로 매끄럽게 옮겨 가고 분석 상자가 민트빛",
    "곡선 정점이 밝아지고 폰 속 금빛 선이 일렁임",
    "금빛 경로 고리가 밝아지고 분석 상자가 한 번 민트빛으로 빛남",
]

n = len(subs["subs"])
assert len(scenes) == len(motions) == len(scenes_ko) == len(motions_ko) == n
for i, (s, m, sk, mk) in enumerate(zip(scenes, motions, scenes_ko, motions_ko), 1):
    print(f"cut {i}: scene {len(s)} motion {len(m)} | ko {len(sk)} {len(mk)}")
    assert len(sk) <= 130 and len(mk) <= 80, (i, len(sk), len(mk))

for folder, sc, mo in (("plans_ep30_en", scenes, motions), ("plans_ep30", scenes_ko, motions_ko)):
    out = {"title": subs["title"], "image_style": style,
           "cuts": [{"subtitle": t, "scene": a, "motion": b} for t, a, b in zip(subs["subs"], sc, mo)]}
    (KIT / folder).mkdir(parents=True, exist_ok=True)
    (KIT / folder / f"{ID}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("written", ID)
