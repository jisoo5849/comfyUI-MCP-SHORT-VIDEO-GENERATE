import json
from pathlib import Path

SID = "e24"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
CAM = "The camera remains locked off. Nothing enters the frame. "
RED = "four glossy red balls"
BLUE = "four glossy blue balls"
TABLE = "flat dark navy tabletop"
SPHERE = "a transparent glass sphere with a small golden arrow inside"
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
PC = "a small desktop computer with a blank softly glowing screen"

scenes = [
    f"A {TABLE} in a quiet lab, lit softly from above. In the upper middle, {RED} and {BLUE} lie mixed together in one tangled cluster, red and blue side by side. A thin straight golden thread lies across the table beside them, unable to keep the colors on separate sides.",
    f"The same {TABLE}. The {RED} now float in a level row above the table, while the {BLUE} stay resting on it below. Between the two layers, a thin flat sheet of frosted glass hangs perfectly level in the air, sorting red above from blue below in one clean stroke.",
    f"A deep navy space above the {TABLE}. In the upper middle, {SPHERE} glows gold. Below it, a smooth dome of soft blue light rises from the table: the {RED} rest high on top of the dome and the {BLUE} rest around its base, with a thin flat plane of golden light lying level between them.",
    "A clean factory inspection bench under cool light. In the upper middle, six polished steel ball bearings rest in a neat row on a dark tray. Five gleam evenly, and one looks almost the same but glows with a faint coral-red outline. A small brass magnifier rests beside the tray.",
    "Macro close-up of two nearly identical polished steel ball bearings side by side on the dark tray. The left one sits in plain grey light; the right one carries a tiny dent no bigger than a grain of sand, outlined by a thin mint-green ring of light. Shallow focus softly blurs the rest.",
    f"A dim office late at night, lit by one desk lamp. An empty office chair is pushed back from the desk. In the upper middle, a slim monitor displays a dense knot of tangled curves glowing soft coral-red, impossible to read. The {RED} and {BLUE} lie scattered and mixed across the desk.",
    f"A bright white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor displays wordless colored rounded blocks in a neat flowchart. In front, the red balls and blue balls rest in two tidy groups.",
    f"On a white desk sits {BOX}. Above it, the {RED} float in a level row over a thin flat plane of mint-green light, and the {BLUE} rest below. To the right sits {PC}.",
    f"A sunlit factory office. In the upper middle, a wall monitor displays one smooth curve rising steeply to a bright mint-green peak, with no axes. Below it on the desk sits {BOX}, beside the dark tray of six steel ball bearings, all gleaming.",
    f"A dark polished surface. In the upper middle sits {BOX}. Above it, the {RED} float in a level row over a thin flat plane of mint-green light, and the {BLUE} rest below it, cleanly sorted.",
]
motions = [
    CAM + "The glossy balls catch a soft highlight one after another while the straight golden thread glints faintly, then everything holds still.",
    CAM + "The floating red balls bob very gently in place and the frosted glass sheet glows softly along its edge, then everything holds still.",
    CAM + "The dome of blue light glows softly brighter and the golden plane shimmers between the two groups, then everything holds still.",
    CAM + "The faint coral-red outline around one bearing pulses softly while the other five gleam steadily, then everything holds still.",
    CAM + "The thin mint-green ring around the tiny dent glows brighter while the grey bearing stays dim, then everything holds still.",
    CAM + "The tangled coral-red curves on the monitor flicker faintly and the lamp light dims a little, then everything holds still.",
    CAM + "The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    CAM + "The mint-green plane shimmers softly between the red and blue balls and the analysis box glows a little brighter, then everything holds still.",
    CAM + "The rising curve glows brighter at its peak and the six bearings gleam with a soft mint-green sheen, then everything holds still.",
    CAM + "The mint-green plane brightens in one gentle pulse and the analysis box glows with it, then everything holds still.",
]
ko_scenes = [
    "조용한 실험실의 남색 탁자, 빨간 공 넷과 파란 공 넷이 한데 뒤섞여 있고 옆의 곧은 금빛 실로는 나눌 수 없음",
    "같은 탁자, 빨간 공 넷만 위로 떠 한 줄로 놓이고 파란 공 넷은 아래에 남음, 사이에 얇은 반투명 유리판이 수평으로 떠 깔끔히 나눔",
    "남색 공간 위쪽에 금빛 화살표 유리 구슬, 아래 탁자에서 솟은 푸른 빛 언덕 꼭대기엔 빨간 공, 기슭엔 파란 공, 사이에 금빛 평면",
    "공장 검사대 어두운 쟁반 위 강철 볼베어링 여섯, 다섯은 고르게 빛나고 거의 같은 하나에 희미한 산호빛 윤곽, 옆에 황동 돋보기",
    "거의 같은 볼베어링 둘 매크로, 왼쪽은 회색 빛, 오른쪽엔 모래알만 한 흠에 얇은 민트빛 고리",
    "스탠드만 켜진 늦은 밤 사무실, 뒤로 밀린 빈 의자, 모니터에 엉킨 산호빛 곡선, 책상 위 흩어져 섞인 빨간·파란 공",
    "밝은 흰 책상 위 민트빛 분석 상자, 옆 모니터에 글자 없는 색 블록 흐름도, 앞에 두 무리로 정돈된 빨간·파란 공",
    "흰 책상 위 분석 상자, 위로 빨간 공 넷이 민트빛 평면 위에 떠 있고 파란 공 넷은 아래 책상에, 오른쪽 빈 화면 컴퓨터",
    "햇살 드는 공장 사무실, 벽 모니터 곡선이 민트빛 정점으로 상승, 책상 위 분석 상자와 빛나는 볼베어링 여섯 쟁반",
    "어두운 광택 바닥 위 분석 상자, 위로 빨간 공 넷이 민트빛 평면 위에, 파란 공 넷은 아래에 깔끔히 나뉨",
]
ko_motions = [
    "공들이 차례로 은은히 반짝이고 곧은 금빛 실이 희미하게 빛남",
    "떠 있는 빨간 공이 제자리에서 살짝 출렁이고 유리판 가장자리가 은은히 빛남",
    "푸른 빛 언덕이 조금 밝아지고 금빛 평면이 두 무리 사이에서 일렁임",
    "베어링 하나의 산호빛 윤곽이 맥박치고 나머지 다섯은 고르게 빛남",
    "흠 둘레 민트빛 고리가 밝아지고 회색 베어링은 어두운 채",
    "엉킨 산호빛 곡선이 희미하게 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛으로 빛남",
    "민트빛 평면이 공 사이에서 일렁이고 분석 상자가 조금 밝아짐",
    "곡선 정점이 밝아지고 베어링 여섯이 민트빛으로 반짝임",
    "민트빛 평면이 한 번 밝아지고 분석 상자도 함께 빛남",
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
