import json
from pathlib import Path

SID = "e28"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
LOCK = "The camera remains locked off. Nothing enters the frame. "
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
# recurring props (identical words every time)
HAY = "a huge round haystack of golden straw"
HAY_S = "a small round haystack of golden straw"
NEEDLE = "one slim silver needle"
MAG = "a small brass magnifier"
PC = "a small desktop computer with a blank softly glowing screen"
SPHERE = "a transparent glass sphere with a small golden arrow inside"
STUDIO = "a dark navy studio with a polished dark table"

scenes = [
    f"A wide farm field at dusk under a deep navy sky with a warm gold horizon. In the upper middle rises {HAY}, quiet and still. Halfway up its side, {NEEDLE} glints with a tiny spark of gold light, almost lost in the straw.",
    f"Inside {STUDIO}. On the table rests {HAY_S}. Above it floats {SPHERE}, and soft rings of blue light spread over the straw, where {NEEDLE} glows bright gold.",
    f"A plain grey office desk. On the left sits {PC} in plain grey light. In front of it stands one straight row of six small closed grey boxes. {MAG.capitalize()} rests before the first box on the left, which glows faintly; the rest wait in grey shadow.",
    f"Inside {STUDIO}. In the upper middle stand six rounded blocks in a row with no labels: five short plain grey ones and, fourth from the left, one tall block glowing bright gold. On top of the tall gold block rests {NEEDLE}.",
    f"A modern data center at night, rows of server racks with small blue status lights fading into the distance. In the upper middle stands a smartphone on a small stand, its display holding a blank rounded bar at the top and colorful rounded product cards below, with no writing.",
    f"A dim office desk late at night under one desk lamp. An empty office chair is pushed back. In the upper middle a monitor glows with a dense knot of tangled grey lines tinted soft coral-red. On the desk sits {HAY_S}, its needle hidden from view.",
    f"A bright tidy desk in daylight. In the upper middle stands {BOX}. Beside it a slim monitor displays neat colorful rounded blocks lining up in quick tidy rows, with no writing. In front rests {MAG}.",
    f"A white and navy scene. Above {BOX} floats a thin precise mint-green target ring, and at its exact center floats {NEEDLE}, glowing bright gold.",
    f"A sunlit startup office with a window onto a modern city. On a white desk stands {BOX}. Beside it a smartphone on a small stand displays neat colorful rounded product cards, and a slim monitor glows with one smooth mint-green curve rising to a bright peak.",
    f"Inside {STUDIO}. On the table rests {HAY_S}. In front of it stands {BOX}, and {NEEDLE} lies on the table before the box, glowing bright gold.",
]
motions = [
    "A tiny spark of gold light glints on the silver needle in the haystack and the straw stirs faintly in a soft breeze, then everything holds still.",
    "The soft blue rings spread slowly over the haystack and the needle glows brighter gold with each ring, then everything holds still.",
    "A faint glow moves slowly from the first grey box to the second, one at a time, while the magnifier stays still, then everything holds still.",
    "The tall gold block glows brighter while the five grey blocks dim a little, and the needle on top glints, then everything holds still.",
    "The small blue status lights blink across the racks and the cards on the phone shift gently into a new order, then everything holds still.",
    "The coral-red tint on the monitor pulses slowly while the lamp light stays steady, then everything holds still.",
    "The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    "The mint-green target ring pulses softly around the glowing needle and the analysis box brightens, then everything holds still.",
    "The mint-green curve glows brighter at its peak and the cards on the phone shift into a neater order, then everything holds still.",
    "The silver needle glints bright gold and the analysis box brightens once in mint-green, then everything holds still.",
]
ko_scenes = [
    "해 질 녘 남색 하늘 아래 넓은 들판, 위쪽에 거대한 황금빛 건초더미, 중턱에 가는 은빛 바늘 하나가 작게 금빛으로 반짝임",
    "남색 스튜디오 탁자 위 작은 건초더미, 위에 금빛 화살표 유리구, 푸른 빛 고리가 퍼지며 바늘 하나가 금빛으로 빛남",
    "회색 사무 책상, 왼쪽 회색빛 데스크톱 컴퓨터, 앞에 닫힌 회색 상자 여섯이 일렬, 첫 상자 앞 황동 돋보기, 첫 상자만 희미하게 빛남",
    "남색 스튜디오, 라벨 없는 둥근 블록 여섯: 회색 낮은 블록 다섯과 넷째 자리의 높은 금빛 블록, 그 위에 은빛 바늘",
    "밤의 데이터센터 서버 랙, 받침대 위 스마트폰에 빈 둥근 막대와 색 상품 카드(글자 없음)",
    "늦은 밤 스탠드 켜진 책상, 빈 의자, 모니터에 산호빛 엉킨 회색 선, 책상 위 바늘이 숨은 작은 건초더미",
    "밝은 책상 위 민트빛 분석 상자, 옆 모니터에 색 둥근 블록이 빠르게 줄지어 정렬(글자 없음), 앞에 황동 돋보기",
    "분석 상자 위 가는 민트빛 과녁 고리, 그 정중앙에 금빛으로 빛나는 은빛 바늘",
    "햇살 드는 사무실, 분석 상자 옆 스마트폰에 색 상품 카드, 모니터에 정점으로 오르는 민트 곡선",
    "남색 스튜디오 탁자 위 작은 건초더미, 그 앞 분석 상자, 상자 앞에 금빛으로 빛나는 은빛 바늘",
]
ko_motions = [
    "건초더미 속 바늘에 작은 금빛이 반짝이고 짚이 살짝 흔들림",
    "푸른 고리가 천천히 퍼지고 고리마다 바늘이 더 금빛으로 밝아짐",
    "희미한 빛이 첫 상자에서 둘째 상자로 하나씩 천천히 옮겨 감",
    "높은 금빛 블록이 밝아지고 회색 블록은 조금 흐려지며 바늘이 반짝임",
    "서버 표시등이 깜빡이고 폰의 카드가 새 순서로 살짝 바뀜",
    "모니터 산호빛이 천천히 맥박치고 스탠드 빛은 그대로",
    "블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 빛남",
    "민트 과녁 고리가 바늘 둘레에서 은은히 맥박치고 상자가 밝아짐",
    "민트 곡선 정점이 밝아지고 폰 카드가 가지런해짐",
    "은빛 바늘이 금빛으로 반짝이고 분석 상자가 한 번 민트빛으로 밝아짐",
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
