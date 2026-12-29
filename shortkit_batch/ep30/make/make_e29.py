"""e29 EP.29 양자 최적화 (QAOA / 어닐링) — scene/motion 기획 생성 (영문판 + 한글판)."""
import json
from pathlib import Path

ID = "e29"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
KIT = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[ID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[ID]["image_style"]

END = "No numbers, letters, or labels anywhere."
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
L = "The camera remains locked off. Nothing enters the frame."
H = "then everything holds still."

# recurring props (identical words every time)
TRAY = "a clear glass puzzle tray holding six colored rounded glass tiles"
LAND = "a smooth glass landscape model of rolling hills and valleys"
BALL = "a small glowing golden ball"
QB = "a transparent glass sphere with a small golden arrow inside"
MODELS = ("a miniature factory model, a small neat stack of six gold coins, and a miniature wind turbine beside a small "
          "solar panel")
NIGHT = "An office desk late at night, lit by one small desk lamp."
TANGLE = "a slim monitor glows soft coral-red with dense tangled abstract wavy shapes that cannot be read"


def cap(s):
    return s[0].upper() + s[1:]


scenes = [
    f"A modern operations room at night, a night city glowing through the window. In the upper middle stands a large tilted "
    f"glass planning board with six colored rounded blocks in uneven rows; several blocks overlap with a soft coral-red glow "
    f"where they collide, and thin colored threads tangle between them. {END}",

    f"Close view of {TRAY} on a dark desk. On the left, one tile sits neatly in place glowing mint-green, while on the "
    f"opposite right side another tile sits crooked, glowing soft coral-red. {END}",

    f"The same {TRAY[2:]} on the dark desk, now with all six tiles aligned in one perfect grid, glowing soft blue and gold. "
    f"Above it floats {QB}, its light spreading calmly over the tray. {END}",

    f"A deep navy space. In the upper middle lies {LAND}, lit from within by soft blue light. {cap(BALL)} rests in the "
    f"deepest valley, and a faint blue shimmer of cooling light drifts over the hills around it. {END}",

    f"A wide white table in soft daylight with navy shadows. In the upper middle stand {MODELS}, side by side, linked by "
    f"thin glowing blue threads of light. {END}",

    f"{NIGHT} In the upper middle {TANGLE}. Beside it rests {TRAY}, its tiles sitting crooked, and an empty office chair "
    f"is pushed back from the desk. {END}",

    f"A bright tidy white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor glows with wordless "
    f"colored rounded blocks stacking into a neat flowchart. In front rests {TRAY}. {END}",

    f"A calm white and navy room. A glowing 3D network of layered spheres floats above {BOX}. Beside it lies {LAND}, with "
    f"{BALL} resting in the deepest valley. {END}",

    f"A bright modern operations room in daylight. In the upper middle stand {MODELS}, each glowing soft mint-green. Behind "
    f"them a slim monitor glows with one smooth curve rising to a bright peak. {END}",

    f"A dark polished desk in soft navy light. In the upper middle stands {BOX}. In front of it rests {TRAY}, all six tiles "
    f"aligned in one perfect grid and glowing warm gold. {END}",
]

motions = [
    f"{L} The coral-red glow where the blocks overlap pulses and the tangled threads flicker, {H}",
    f"{L} The mint-green tile on the left glows brighter while the crooked tile on the right pulses coral-red, {H}",
    f"{L} A soft wave of blue and gold light sweeps across the aligned tiles, {H}",
    f"{L} The golden ball in the deepest valley glows brighter while the blue shimmer over the hills fades, {H}",
    f"{L} The wind turbine blades turn slowly and the blue threads between the models pulse softly, {H}",
    f"{L} The tangled shapes on the monitor flicker faintly in coral-red and the desk lamp light dims a little, {H}",
    f"{L} The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, {H}",
    f"{L} The layered spheres settle into tidy rows and the golden ball in the valley glows brighter, {H}",
    f"{L} The three models glow brighter mint-green together and the peak of the curve shines, {H}",
    f"{L} The aligned tiles glow brighter gold and the analysis box glows mint-green once, {H}",
]

scenes_ko = [
    "밤 도시가 창밖에 보이는 관제실, 기울어진 유리 일정판에 색 블록 6개가 들쭉날쭉, 겹친 곳마다 산호빛, 사이에 얽힌 색 실",
    "어두운 책상 위 색 유리 조각 6개 든 투명 퍼즐 판 클로즈업, 왼쪽 조각은 제자리에서 민트빛, 반대쪽 조각은 비뚤어져 산호빛",
    "같은 퍼즐 판, 조각 6개가 완벽한 격자로 정렬되어 푸른·금빛, 위에 뜬 금빛 화살표 유리 구슬의 빛이 퍼짐(양자 최적화)",
    "남색 공간, 안에서 푸르게 빛나는 유리 언덕·골짜기 지형 모형, 가장 깊은 골짜기에 금빛 공, 언덕 위로 식어 가는 푸른 빛",
    "햇살 드는 흰 탁자 위 공장 모형, 금화 6개 더미, 풍력 발전기와 태양광 판 모형이 나란히, 가는 푸른 빛 실로 이어짐",
    "늦은 밤 사무실 책상, 산호빛 모니터에 알 수 없는 뒤엉킨 물결 모양, 옆에 조각이 비뚤어진 퍼즐 판, 뒤로 밀린 빈 의자",
    "밝은 흰 책상 위 민트빛 흰 분석 상자, 옆 모니터에 글자 없는 색 블록이 흐름도로 쌓임, 앞에 유리 퍼즐 판",
    "흰·남색 공간, 분석 상자 위 입체 다층 구슬 네트워크, 옆 유리 지형 모형의 가장 깊은 골짜기에 금빛 공",
    "햇살 드는 관제실, 공장·금화·풍력과 태양광 모형이 모두 민트빛, 뒤 모니터에 정점으로 오르는 곡선",
    "남색 빛 어두운 책상, 민트빛 흰 분석 상자 앞에 조각 6개가 완벽히 정렬되어 금빛으로 빛나는 퍼즐 판",
]
motions_ko = [
    "블록이 겹친 곳의 산호빛이 맥박치고 얽힌 실이 깜빡임",
    "왼쪽 민트빛 조각이 밝아지고 오른쪽 비뚤어진 조각이 산호빛으로 맥박침",
    "정렬된 조각 위로 푸른·금빛 물결이 부드럽게 지나감",
    "골짜기 금빛 공이 밝아지고 언덕 위 푸른 빛이 잦아듦",
    "풍력 날개가 천천히 돌고 모형 사이 푸른 빛 실이 은은히 맥박침",
    "모니터의 뒤엉킨 모양이 산호빛으로 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛",
    "구슬이 층층이 정렬되고 골짜기 금빛 공이 밝아짐",
    "세 모형이 함께 더 밝은 민트빛, 곡선 정점이 빛남",
    "정렬된 조각이 더 밝은 금빛, 분석 상자가 한 번 민트빛으로 빛남",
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
