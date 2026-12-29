import json
from pathlib import Path

SID = "e09"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
CAM = "The camera remains locked off. Nothing enters the frame. "
MAZE = "large tabletop maze of clear glass walls glowing soft blue on a dark navy floor"
MARBLE = "small glowing gold glass marble"
SPHERE = "a transparent glass sphere with a small golden arrow inside"
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
PC = "a small desktop computer with a blank softly glowing screen"

scenes = [
    f"Seen from high above, a {MAZE}, its winding corridors branching in every direction. At the entrance near the bottom rests a single {MARBLE}, alone. Far away in the upper middle, the exit glows with a bright warm golden light. The room around it fades into deep navy darkness.",
    f"Seen from above, the same {MAZE}. Six identical copies of the {MARBLE} rest at the same moment in six different branching corridors, one at every fork, each with a short streak of golden light behind it, all heading toward the bright golden exit in the upper middle.",
    f"Close view inside the same {MAZE}, now in plain grey light. A single small grey steel marble rests against a dead-end wall in the upper middle, and a faint grey trail loops behind it, back along the same corridor it came from. All the other corridors stay dark.",
    f"Seen from above, the same {MAZE}. A wave of bright blue light fills every corridor at once, flowing through all the branches together and reaching the bright golden exit in the upper middle. At the entrance rests {SPHERE}, glowing gold.",
    "A cozy cafe table by a window at dusk. In the upper middle, a smartphone stands upright on a small stand, displaying six colorful rounded blank cards. Around it rise the clear glass walls of a small tabletop maze glowing soft blue, its corridors branching away in every direction toward blurred city lights.",
    "A dim office late at night, lit by one desk lamp. An empty office chair is pushed back from the desk. In the upper middle, a slim monitor displays a tangled knot of maze-like lines glowing soft coral-red, impossible to follow. A small clear glass maze model and scattered blank paper rest on the desk.",
    f"A bright white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor displays wordless colored rounded blocks in a neat flowchart. In front rests a small clear glass maze model with one golden path glowing through it.",
    f"On a white desk sits {BOX}. Above it float six colorful rounded blank cards in three neat pairs, each pair joined by a thin glowing thread of mint-green light. To the right sits {PC}.",
    f"A sunlit startup office. In the upper middle, a wall monitor displays one smooth curve rising steeply to a bright mint-green peak, with no axes or writing. Below it on the desk sits {BOX}, beside a smartphone displaying three rounded mint-green cards.",
    f"Seen from above, the same {MAZE}. One single bright golden path runs cleanly through it from the entrance to the exit. At the exit in the upper middle sits {BOX}.",
]
motions = [
    CAM + "The blue glass walls shimmer softly and the golden glow at the exit pulses gently, then everything holds still.",
    CAM + "The short golden streaks behind all six marbles glow brighter together in one soft pulse, then everything holds still.",
    CAM + "The faint grey trail behind the marble flickers dimly while the dead-end wall glows a dull grey, then everything holds still.",
    CAM + "The blue light in every corridor brightens together and the golden exit glows warmer, then everything holds still.",
    CAM + "The six colored cards on the phone brighten softly in turn and the maze walls shimmer blue, then everything holds still.",
    CAM + "The tangled coral-red lines on the monitor flicker faintly and the lamp light dims a little, then everything holds still.",
    CAM + "The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    CAM + "The thin threads between the card pairs brighten one after another and the analysis box glows softly, then everything holds still.",
    CAM + "The rising curve glows brighter at its peak and the mint-green cards on the phone pulse softly, then everything holds still.",
    CAM + "The golden path brightens from the entrance toward the exit and the analysis box glows brighter mint-green, then everything holds still.",
]
ko_scenes = [
    "높은 곳에서 내려다본 거대한 푸른 유리 미로, 입구에 금빛 구슬 하나가 홀로 놓이고 위쪽 멀리 출구가 금빛으로 빛남",
    "같은 유리 미로를 위에서, 똑같은 금빛 구슬 여섯이 여섯 갈림길에 동시에 놓여 금빛 꼬리를 남기며 출구를 향함",
    "회색빛 미로 안 클로즈업, 회색 쇠구슬 하나가 막다른 벽 앞에 서 있고 뒤로 왔던 길을 되짚은 희미한 회색 자취",
    "같은 미로를 위에서, 푸른 빛 물결이 모든 골목을 한꺼번에 채워 금빛 출구에 닿음, 입구에 금빛 화살표 유리 구슬",
    "해 질 녘 창가 카페 테이블, 거치대 위 스마트폰에 색 카드 여섯, 주위로 작은 푸른 유리 미로 벽이 사방으로 뻗음",
    "스탠드만 켜진 늦은 밤 사무실, 뒤로 밀린 빈 의자, 모니터에 엉킨 산호빛 미로 선, 책상 위 작은 유리 미로와 빈 종이",
    "밝은 흰 책상 위 민트빛 분석 상자, 옆 모니터에 글자 없는 색 블록 흐름도, 앞에 금빛 길 하나가 빛나는 작은 유리 미로",
    "흰 책상 위 분석 상자, 위로 색 카드 여섯이 세 쌍으로 떠 민트빛 실로 이어짐, 오른쪽 빈 화면 컴퓨터",
    "햇살 드는 사무실, 벽 모니터 곡선이 민트빛 정점으로 상승, 책상 위 분석 상자와 민트빛 카드 셋의 스마트폰",
    "같은 유리 미로를 위에서, 입구부터 출구까지 금빛 길 하나가 곧게 이어지고 출구에 분석 상자가 빛남",
]
ko_motions = [
    "유리 벽이 은은히 일렁이고 출구의 금빛이 부드럽게 맥박침",
    "여섯 구슬 뒤 금빛 꼬리가 함께 한 번 밝아짐",
    "구슬 뒤 회색 자취가 희미하게 깜빡이고 막다른 벽이 흐린 회색으로 빛남",
    "모든 골목의 푸른 빛이 함께 밝아지고 출구가 더 따뜻하게 빛남",
    "폰의 색 카드가 차례로 밝아지고 미로 벽이 푸르게 일렁임",
    "엉킨 산호빛 선이 희미하게 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛으로 빛남",
    "카드 쌍 사이 실이 차례로 밝아지고 분석 상자가 은은히 빛남",
    "곡선 정점이 밝아지고 폰의 민트빛 카드가 맥박침",
    "금빛 길이 입구에서 출구 쪽으로 밝아지고 분석 상자가 더 밝아짐",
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
