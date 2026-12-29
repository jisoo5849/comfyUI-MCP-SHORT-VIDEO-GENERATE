import json
from pathlib import Path

SID = "e19"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
CAM = "The camera remains locked off. Nothing enters the frame. "
BUDS = "pair of white wireless earbuds resting beside their closed white charging case"
TRAY = "shallow dark slate tray of still water"
SPHERE = "a transparent glass sphere with a small golden arrow inside"
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
PC = "a small desktop computer with a blank softly glowing screen"

scenes = [
    f"A dark modern desk by a window onto a busy night city of blurred traffic lights. In the upper middle, a {BUDS} on a soft grey felt pad. Around them, jagged coral-red ribbons of light, like visible city noise, drift in from the window and fade into calm darkness just before they reach the earbuds.",
    f"Close view above the same {BUDS}. Two glowing wavy ribbons of light float side by side: a coral-red wave and an exactly opposite blue wave whose peaks meet the other's dips. Where they overlap on the right, they merge into one calm, flat line of soft white light.",
    f"A {TRAY} on a dark lab bench in deep navy light. Two sets of circular ripples spread from two points and overlap across the water. In the upper middle, where they meet, one tall bright golden crest rises, while elsewhere the ripples cancel into calm dark water. Beside the tray rests {SPHERE}.",
    "A quiet research lab at night. In the upper middle, a slim monitor displays two neat clusters of small rounded dots, blue on the left and gold on the right, with one single coral-red dot sitting in the wrong cluster, glowing as a warning. A small brass magnifier rests on the bench in front of the monitor.",
    f"Two slim monitors side by side on the same lab bench. The left one, in plain grey light, displays a smooth line wrapped in a wide, blurry grey band of error. The right one displays the same line wrapped in a thin, tight mint-green band. The {TRAY} rests calmly in front.",
    "A dim research office late at night, lit by one desk lamp. An empty office chair is pushed back from the desk. In the upper middle, a slim monitor displays a dense tangle of overlapping wavy lines glowing soft coral-red, impossible to read. Scattered blank paper and a small brass magnifier lie on the desk.",
    f"A bright white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor displays wordless colored rounded blocks in a neat flowchart. In front rests the {TRAY}, with one golden crest in its ripples.",
    f"On a white desk sits {BOX}. Above it, several faint coral-red wavy ribbons of light fade away, while one smooth wave of mint-green light grows strong and bright. To the right sits {PC}.",
    f"A research lab in morning light. In the upper middle, a slim monitor displays two neat clusters of rounded dots, blue and gold, every dot in its right place. Below it on the bench sits {BOX}, beside {PC}.",
    f"The {TRAY} on a dark polished surface, calm except for one bright golden crest in the middle. Behind it in the upper middle sits {BOX}, beside the {BUDS}.",
]
motions = [
    CAM + "The jagged coral-red noise ribbons flicker and fade softly as they near the earbuds, which glow a faint calm blue, then everything holds still.",
    CAM + "The two opposite waves shimmer gently and the flat white line on the right glows a little brighter, then everything holds still.",
    CAM + "The two sets of ripples spread slowly across the still tray and the single golden crest glows brighter, then everything holds still.",
    CAM + "The single coral-red dot pulses softly while the blue and gold clusters stay calm, then everything holds still.",
    CAM + "The wide grey band on the left flickers dimly while the thin mint-green band on the right glows steadily, then everything holds still.",
    CAM + "The tangled coral-red lines on the monitor flicker faintly and the lamp light dims a little, then everything holds still.",
    CAM + "The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    CAM + "The faint coral-red ribbons dim away and the mint-green wave glows steadily brighter, then everything holds still.",
    CAM + "The dots on the monitor glow softly mint-green at their edges and the analysis box pulses gently once, then everything holds still.",
    CAM + "The golden crest on the calm water glows brighter and the analysis box shines mint-green, then everything holds still.",
]
ko_scenes = [
    "번잡한 밤 도시 창가의 어두운 책상, 펠트 위 흰 무선 이어폰과 닫힌 충전 케이스, 창에서 들어온 산호빛 소음 리본이 이어폰 앞에서 사라짐",
    "같은 이어폰 위 클로즈업, 산호빛 파동과 정반대 푸른 파동이 나란히 떠 있고 오른쪽에서 겹쳐 잔잔한 흰 일직선이 됨",
    "남색 빛 실험대 위 물이 담긴 얕은 석판 쟁반, 두 물결이 겹쳐 가운데 금빛 마루 하나만 솟고 나머지는 잔잔, 옆에 유리 구슬",
    "밤 연구실 모니터, 푸른 점 무리와 금빛 점 무리 사이 잘못 들어간 산호빛 점 하나가 경고처럼 빛남, 앞에 황동 돋보기",
    "나란한 모니터 둘, 왼쪽 회색 화면은 선 둘레 넓고 흐린 오차 띠, 오른쪽은 얇은 민트빛 띠, 앞에 잔잔한 물 쟁반",
    "스탠드만 켜진 늦은 밤 연구실, 뒤로 밀린 빈 의자, 모니터에 겹겹이 엉킨 산호빛 파형, 흩어진 빈 종이와 돋보기",
    "밝은 흰 책상 위 민트빛 분석 상자, 옆 모니터에 글자 없는 색 블록 흐름도, 앞에 금빛 마루 하나가 솟은 물 쟁반",
    "흰 책상 위 분석 상자, 위로 희미한 산호빛 파동들이 사라지고 매끈한 민트빛 파동 하나가 강해짐, 오른쪽 빈 화면 컴퓨터",
    "아침 빛 연구실, 모니터에 제자리를 찾은 푸른·금빛 점 무리, 작업대 위 분석 상자와 빈 화면 컴퓨터",
    "어두운 광택 바닥 위 잔잔한 물 쟁반에 금빛 마루 하나, 뒤 위쪽에 분석 상자, 옆에 흰 무선 이어폰과 케이스",
]
ko_motions = [
    "산호빛 소음 리본이 이어폰 앞에서 깜빡이며 사라지고 이어폰이 은은한 푸른빛",
    "두 반대 파동이 일렁이고 오른쪽 흰 일직선이 조금 밝아짐",
    "두 물결이 천천히 퍼지고 금빛 마루 하나가 더 밝아짐",
    "산호빛 점 하나가 맥박치고 두 점 무리는 고요",
    "왼쪽 회색 띠는 흐리게 깜빡이고 오른쪽 민트빛 띠는 또렷이 빛남",
    "엉킨 산호빛 파형이 희미하게 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛으로 빛남",
    "산호빛 리본이 옅어지고 민트빛 파동이 점점 밝아짐",
    "점들 가장자리가 민트빛으로 빛나고 분석 상자가 한 번 맥박침",
    "잔잔한 물 위 금빛 마루가 밝아지고 분석 상자가 민트빛으로 빛남",
]
assert len(scenes) == len(motions) == len(ko_scenes) == len(ko_motions) == len(subs["subs"]) == 10
for s in ko_scenes:
    assert len(s) <= 130, (len(s), s)
for s in ko_motions:
    assert len(s) <= 80, (len(s), s)
en = {"title": subs["title"], "image_style": style,
      "cuts": [{"subtitle": s, "scene": sc + END, "motion": mo} for s, sc, mo in zip(subs["subs"], scenes, motions)]}
ko = {"title": subs["title"], "image_style": style,
      "cuts": [{"subtitle": s, "scene": sc, "motion": mo} for s, sc, mo in zip(subs["subs"], ko_scenes, ko_motions)]}
for d, p in ((en, K / "plans_ep30_en" / f"{SID}.json"), (ko, K / "plans_ep30" / f"{SID}.json")):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for i, c in enumerate(en["cuts"], 1):
    print(i, len(c["scene"]), len(c["motion"]))
