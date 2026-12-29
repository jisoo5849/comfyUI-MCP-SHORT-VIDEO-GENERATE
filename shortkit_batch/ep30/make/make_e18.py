import json
from pathlib import Path

SID = "e18"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
LOCK = "The camera remains locked off. Nothing enters the frame. "
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
# recurring props (identical words every time)
PAPER = "a neatly folded thick square of plain white paper"
MOON = "a huge bright full moon"
PAIR = "two matching glass spheres joined by a thin glowing thread"
CUBE = "a large transparent glass cube traced with fine glowing blue grid lines"
PC = "a small desktop computer with a blank softly glowing screen"
KEY = "a large ornate golden key"

scenes = [
    f"A quiet rooftop terrace at night. On a wooden table in the lower part lies {PAPER}. From it rises a towering slender stack of thin white paper layers, climbing straight up into the deep navy sky until its top touches {MOON} in the upper middle.",
    f"The same rooftop table at night under {MOON}. Six stacks of folded white paper stand in a row from left to right, each twice as tall as the one before it, the last soaring high. A soft golden glow traces a steep rising curve over their tops.",
    f"A deep navy space above a dark lab desk. In the upper middle three transparent glass spheres with small golden arrows inside float in a row, joined by thin glowing threads. Around them glow three nested glass cubes with fine blue grid lines, each twice as large as the one inside it.",
    f"A dark lab. In the upper middle stands {CUBE}. In its lower corner a dense tangled knot of dull grey threads sits stuck, while across the upper part the same threads stretch neatly along the grid lines, glowing blue and gold. Beside the cube rest {PAIR}.",
    f"A quiet research lab at night. On the left, {PC} sits in plain grey light, dim and still. In the upper middle stands {CUBE}, and in front of it lies {KEY}, glowing warm gold, with {PAIR} resting beside it.",
    f"A dim research desk late at night under one desk lamp. An empty chair is pushed back. In the upper middle a monitor glows with a dense knot of tangled grey lines tinted soft coral-red. Three crumpled balls of white paper lie on the desk beside {PAIR}.",
    f"A bright tidy research desk in daylight. In the upper middle stands {BOX}. Beside it a slim monitor displays neat colorful rounded blocks stacking into layered rows, with no writing. In front rest {PAIR}.",
    f"A white and navy scene. Above {BOX} floats {CUBE}. Inside the cube, blue and gold threads lie neatly along the grid lines, and only a small grey knot remains in one corner.",
    f"A sunlit research lab. In the upper middle a slim monitor glows with one smooth mint-green curve rising steeply to a bright peak. On the desk below stands {BOX}, beside {PAIR}, both glowing mint-green.",
    f"The rooftop terrace at night under {MOON}. On the table stands {BOX}, with {PAPER} beside it. Above the box floats {CUBE}.",
]
motions = [
    "Soft moonlight glows along the tall paper stack and the full moon brightens gently, then everything holds still.",
    "A warm golden glow travels along the tops of the paper stacks from left to right, brightening the steep curve, then everything holds still.",
    "The nested glass cubes light up one after another from the smallest to the largest while the threads between the spheres shimmer, then everything holds still.",
    "The neat threads along the grid lines glow brighter blue and gold while the grey knot fades dimmer, then everything holds still.",
    "The golden key glows brighter and the grid lines of the glass cube light up blue one after another, then everything holds still.",
    "The coral-red glow on the monitor pulses slowly and the thread between the two glass spheres flickers faintly, then everything holds still.",
    "The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    "The small grey knot in the corner of the cube fades as the neat threads glow brighter, and the analysis box glows mint-green, then everything holds still.",
    "The mint-green curve glows brighter at its peak and the thread between the glass spheres shimmers, then everything holds still.",
    "The moonlight brightens softly and the grid lines of the floating cube glow from blue to mint-green, then everything holds still.",
]
ko_scenes = [
    "밤의 옥상 테라스, 나무 탁자 위 접힌 흰 종이, 거기서 얇은 종이층 기둥이 남색 하늘로 솟아 거대한 보름달에 닿음",
    "같은 옥상 탁자, 보름달 아래 접힌 종이 더미 여섯이 왼쪽부터 두 배씩 높아지고, 꼭대기를 잇는 가파른 금빛 곡선",
    "남색 공간, 금빛 화살표 유리구 셋이 빛 실로 이어져 떠 있고, 둘레에 두 배씩 커지는 푸른 격자 유리 큐브 셋이 겹겹이",
    "어두운 연구실, 푸른 격자 유리 큐브 아래 구석엔 엉킨 회색 실 뭉치, 위쪽엔 같은 실이 격자 따라 가지런히 빛남, 옆에 얽힌 유리구 한 쌍",
    "밤의 연구실, 왼쪽 회색빛 데스크톱 컴퓨터는 멈춘 듯 흐림, 가운데 격자 큐브 앞 금빛 열쇠와 얽힌 유리구 한 쌍",
    "늦은 밤 스탠드 켜진 연구 책상, 빈 의자, 모니터에 산호빛 엉킨 회색 선, 구겨진 종이 뭉치 셋과 유리구 한 쌍",
    "밝은 연구 책상 위 민트빛 분석 상자, 옆 모니터에 색 둥근 블록이 층층이 쌓임(글자 없음), 앞에 얽힌 유리구 한 쌍",
    "분석 상자 위에 뜬 격자 유리 큐브, 안쪽 실이 격자 따라 가지런하고 구석에 작은 회색 뭉치만 남음",
    "햇살 드는 연구실, 모니터에 가파르게 오르는 민트 곡선, 책상 위 분석 상자와 민트빛 유리구 한 쌍",
    "보름달 아래 옥상 테라스, 탁자 위 분석 상자와 접힌 흰 종이, 상자 위로 뜬 푸른 격자 유리 큐브",
]
ko_motions = [
    "종이 기둥을 따라 달빛이 빛나고 보름달이 은은히 밝아짐",
    "금빛이 종이 더미 꼭대기를 따라 왼쪽에서 오른쪽으로 번짐",
    "작은 큐브부터 큰 큐브까지 차례로 밝아지고 구슬 사이 실이 반짝임",
    "격자 따라 놓인 실은 더 밝아지고 회색 뭉치는 흐려짐",
    "금빛 열쇠가 밝아지고 큐브 격자선이 차례로 푸르게 켜짐",
    "모니터 산호빛이 천천히 맥박치고 유리구 사이 실이 희미하게 깜빡임",
    "블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 빛남",
    "구석 회색 뭉치가 옅어지고 실이 밝아지며 상자가 민트빛으로 빛남",
    "민트 곡선 정점이 밝아지고 유리구 사이 실이 반짝임",
    "달빛이 은은히 밝아지고 큐브 격자선이 푸른빛에서 민트빛으로 바뀜",
]
assert len(scenes) == len(motions) == len(ko_scenes) == len(ko_motions) == len(subs["subs"]) == 10
for a in ko_scenes: assert len(a) <= 130, (len(a), a)
for a in ko_motions: assert len(a) <= 80, (len(a), a)
en = {"title": subs["title"], "image_style": style,
      "cuts": [{"subtitle": s, "scene": sc + END, "motion": LOCK + mo} for s, sc, mo in zip(subs["subs"], scenes, motions)]}
ko = {"title": subs["title"], "image_style": style,
      "cuts": [{"subtitle": s, "scene": sc, "motion": mo} for s, sc, mo in zip(subs["subs"], ko_scenes, ko_motions)]}
for d, p in ((en, K / "plans_ep30_en" / f"{SID}.json"), (ko, K / "plans_ep30" / f"{SID}.json")):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for i, c in enumerate(en["cuts"], 1):
    print(i, len(c["scene"]), len(c["motion"]))
