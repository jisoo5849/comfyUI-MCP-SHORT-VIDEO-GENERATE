import json
from pathlib import Path

SID = "e13"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
LOCK = "The camera remains locked off. Nothing enters the frame. "
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
# recurring props (identical words every time)
CIPHER = "an antique wooden cipher machine with three brass rotor wheels and smooth blank round buttons, no letters on it"
PADLOCK = "a small brass padlock"
MAG = "a small brass magnifier"
CORE = "a gleaming golden quantum computer core shaped like a tiered chandelier, with round gold plates in levels and coiled copper wiring"
WALL = "a large curved wall display glowing with smooth flowing streams of soft blue light"
SPECK = "one tiny coral-red speck"

scenes = [
    f"An old-fashioned dark room at night. On an old oak desk in the upper middle, lit by a warm brass desk lamp, sits {CIPHER}. Beside it rests {PADLOCK}, firmly locked. Deep navy shadows fill the room behind.",
    f"The same old-fashioned dark room. On the oak desk sits {CIPHER}. Behind it stands a tall dark wooden cabinet machine with a row of six large round brass dials on its front, all glowing warm gold. In front, {PADLOCK} rests unlocked.",
    f"A clean modern quantum lab in cool blue light. In the upper middle hangs {CORE}, glowing soft blue and gold. In the lower left sits {CIPHER}, dim in plain grey light.",
    f"A dark modern security operations room at night. In the upper middle stands {WALL}, and {SPECK} hides among the streams. On the desk in front sit {CIPHER} and {PADLOCK}.",
    f"Close view of {WALL} in the dark security room. Among the streams, {SPECK} is now ringed by a bright mint-green circle. On the desk below rest {MAG} and a transparent glass sphere with a small golden arrow inside, glowing gold.",
    f"A dim security lab desk late at night under one desk lamp. An empty office chair is pushed back. In the upper middle a monitor glows with a dense knot of tangled grey lines tinted soft coral-red. On the desk lie {MAG} and {PADLOCK}.",
    f"A bright tidy security lab desk in daylight. In the upper middle stands {BOX}. Beside it a slim monitor displays neat colorful rounded blocks stacking into a clean chain of connected shapes, with no writing. {MAG.capitalize()} rests in front.",
    f"A white and navy scene. Above {BOX} floats a glowing 3D network of five layered blue spheres and one coral-red sphere, linked by thin light threads. The coral-red sphere sits inside a bright mint-green ring.",
    f"A sunlit modern security office. In the upper middle a wall display glows with one smooth mint-green curve rising steeply to a bright peak. Below it on the desk stands {BOX}, beside {PADLOCK}, locked and shining gold.",
    f"The old oak desk at night. On the left sits {CIPHER}. On the right stands {BOX}. Warm golden light flows from the rotor wheels into the box.",
]
motions = [
    "The three brass rotor wheels turn slowly by one small step and the warm lamplight glows steady on the desk, then everything holds still.",
    "The six brass dials on the cabinet machine turn slowly and stop together, and a warm gold glow brightens across them, then everything holds still.",
    "Soft blue light pulses slowly down through the gold levels of the quantum computer core while the old cipher machine stays dim, then everything holds still.",
    "The blue light streams flow gently across the wall display and the tiny coral-red speck blinks once faintly, then everything holds still.",
    "The mint-green circle around the coral-red speck brightens and the blue streams flow gently past it, then everything holds still.",
    "The coral-red tint on the tangled lines pulses slowly while the desk lamp light stays steady, then everything holds still.",
    "The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    "The blue spheres settle into tidy rows and the mint-green ring around the coral-red sphere brightens, then everything holds still.",
    "The mint-green curve glows brighter at its peak and the brass padlock gleams softly, then everything holds still.",
    "Warm golden light flows gently from the rotor wheels into the analysis box, which brightens in mint-green, then everything holds still.",
]
ko_scenes = [
    "옛날식 어두운 방, 황동 스탠드 아래 오크 책상 위 황동 회전 바퀴 셋·글자 없는 둥근 버튼의 나무 암호 기계, 잠긴 황동 자물쇠",
    "같은 방, 암호 기계 뒤 큰 황동 다이얼 여섯이 금빛으로 빛나는 키 큰 나무 캐비닛 기계, 앞에 풀린 자물쇠",
    "푸른빛 현대 양자 연구실, 위쪽에 샹들리에 모양 금빛 양자컴퓨터 코어, 왼쪽 아래 작은 회색빛 암호 기계",
    "밤의 보안 관제실, 곡면 벽 화면에 푸른 빛 흐름과 숨은 산호빛 점 하나, 책상 위 암호 기계와 자물쇠",
    "벽 화면 클로즈업, 푸른 흐름 속 산호빛 점을 민트빛 고리가 둘러쌈, 아래 황동 돋보기와 금빛 화살표 유리구",
    "늦은 밤 스탠드 하나 켜진 보안 연구 책상, 빈 의자, 모니터에 산호빛 엉킨 회색 선, 돋보기와 자물쇠",
    "밝은 보안 연구 책상 위 민트빛 분석 상자, 옆 모니터에 색 둥근 블록이 쌓임(글자 없음), 앞에 황동 돋보기",
    "분석 상자 위 푸른 구체 다섯과 산호빛 구체 하나의 층층 그물, 산호빛 구체를 민트 고리가 둘러쌈",
    "햇살 드는 보안 사무실, 벽 화면에 가파르게 오르는 민트 곡선, 책상 위 분석 상자와 금빛 잠긴 자물쇠",
    "밤의 오크 책상, 왼쪽 암호 기계의 회전 바퀴에서 오른쪽 분석 상자로 금빛이 흘러듦",
]
ko_motions = [
    "황동 회전 바퀴 셋이 한 칸 천천히 돌고 스탠드 빛은 그대로",
    "캐비닛 다이얼 여섯이 천천히 돌다 함께 멈추고 금빛이 밝아짐",
    "양자 코어의 금빛 층을 따라 푸른빛이 천천히 맥박침, 암호 기계는 흐림",
    "벽 화면의 푸른 흐름이 흐르고 산호빛 점이 한 번 희미하게 깜빡임",
    "산호빛 점 둘레 민트 고리가 밝아지고 푸른 흐름이 지나감",
    "엉킨 선의 산호빛이 천천히 맥박치고 스탠드 빛은 그대로",
    "블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 빛남",
    "푸른 구체들이 가지런해지고 산호빛 구체의 민트 고리가 밝아짐",
    "민트 곡선 정점이 밝아지고 자물쇠가 은은히 반짝임",
    "회전 바퀴의 금빛이 상자로 흘러들고 상자가 민트빛으로 밝아짐",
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
