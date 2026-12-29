import json
from pathlib import Path

SID = "e02"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
CAM = "The camera remains locked off. Nothing enters the frame. "
VIOLIN = "a small polished violin resting beside interlocking brass clockwork gears"
DICE = "three ivory dice with round black dots"
SPHERE = "a transparent glass sphere with a small golden arrow inside"
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
PC = "a small desktop computer with a blank softly glowing screen"


def cap(s):
    return s[0].upper() + s[1:]


scenes = [
    f"A dark walnut study at night, lit by a warm desk lamp, with a tall window onto a starry night sky behind. On the old walnut desk in the upper middle, {VIOLIN} sits on the left in warm gold light. On the right, {DICE} rest on a square of dark green felt in cool blue light.",
    f"Close view on the old walnut desk in the dark walnut study. In the upper middle, {VIOLIN} glows in steady warm gold light, precise and orderly. To the right, slightly out of focus in cool blue shadow, {DICE} rest beside a small brass magnifier, wrapped in a faint hazy cloud of tiny flickering blue light specks.",
    f"A modern dark quantum lab bench lit in deep navy and blue. In the upper middle, {SPHERE} glows bright blue on a sleek dark metal chip plate. In front of it, {DICE} rest in a neat row, each now glowing softly blue and gold, joined to the sphere by thin shimmering threads of light.",
    "Macro shot of the old walnut desk in the dark walnut study. Six ivory dice with round black dots rest in one row, each showing a different side. Above them in the upper middle floats a small chart of six rounded blocks with no labels, glowing blue and gold at different heights, all lit at once. On the far left, a single plain grey stone marker sits dark and alone.",
    f"A modern office at night with a wide window onto a glowing night city. In the upper middle, a slim monitor displays one smooth line that fans out into five soft glowing curves of blue and gold, like possible futures, with no axes or writing. On the desk in front of it rest {DICE}, catching the city glow.",
    f"A dim office late at night, lit only by a desk lamp. An empty office chair is pushed back from the desk. In the upper middle, two slim monitors display dense tangled wavy shapes and knotted curves glowing soft coral-red, impossible to read. {cap(DICE)} lie scattered beside a messy stack of blank paper.",
    f"A bright white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor displays wordless colored rounded blocks in a neat flowchart. In front, {DICE} rest in a row, glowing faintly mint-green.",
    f"On a white desk sits {BOX}. Above it floats a glowing network of small glass spheres joined by thin threads of light, beside a small chart of rounded blocks with no labels. To the right sits {PC}.",
    f"A sunlit startup office. In the upper middle, a wall monitor displays one smooth curve rising steeply to a bright mint-green peak, with no axes or writing. Below it on the desk sits {BOX}, beside a smartphone displaying neat colorful rounded cards.",
    f"A dark polished surface. In the upper middle sits {BOX}. In front of it rest {DICE}, glowing mint-green and gold. Behind, in soft focus, {VIOLIN}.",
]
motions = [
    CAM + "The brass gears turn slowly in the warm lamp light while a soft blue glint passes over the resting dice, then everything holds still.",
    CAM + "The brass gears keep turning with a slow steady rhythm while the hazy blue specks around the dice flicker unevenly, then everything holds still.",
    CAM + "The glass sphere brightens with a slow pulse and the thin threads of light shimmer from each die toward it, then everything holds still.",
    CAM + "All six rounded blocks in the small chart glow brighter together in one gentle pulse while the grey stone marker stays dark, then everything holds still.",
    CAM + "The five fanned curves on the monitor shimmer gently one after another and the city lights twinkle softly, then everything holds still.",
    CAM + "The tangled coral-red shapes on the monitors flicker faintly and the lamp light dims a little, then everything holds still.",
    CAM + "The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    CAM + "The threads in the glowing network brighten one after another and the rounded blocks pulse mint-green, then everything holds still.",
    CAM + "The rising curve glows brighter at its peak and the cards on the phone shift into a neater order, then everything holds still.",
    CAM + "One die rocks gently once and settles, and the analysis box glows brighter mint-green, then everything holds still.",
]
ko_scenes = [
    "밤의 호두나무 서재 책상, 왼쪽 따뜻한 금빛 속 작은 바이올린과 맞물린 황동 톱니, 오른쪽 푸른빛 녹색 펠트 위 상아 주사위 셋이 마주 놓임",
    "책상 클로즈업, 금빛 속 바이올린과 황동 톱니가 정돈되어 빛나고, 오른쪽 흐릿한 주사위 셋과 황동 돋보기 주위로 푸른 빛 점이 일렁임",
    "어두운 양자 실험대, 금속 칩 위 금빛 화살표 유리 구슬이 푸르게 빛나고 앞줄 주사위 셋이 가는 빛 실로 구슬과 이어짐",
    "책상 매크로, 서로 다른 눈의 주사위 여섯 위로 라벨 없는 둥근 막대 여섯이 한꺼번에 빛남, 왼쪽 회색 돌 하나는 꺼져 있음",
    "밤 도시 창가 사무실, 모니터에 선 하나가 다섯 갈래 미래 곡선으로 퍼짐(글자 없음), 앞 책상에 주사위 셋",
    "늦은 밤 스탠드만 켜진 사무실, 뒤로 밀린 빈 의자, 모니터 둘에 엉킨 산호빛 곡선, 흩어진 주사위와 빈 종이 더미",
    "밝은 흰 책상 위 민트빛 분석 상자, 옆 모니터에 글자 없는 색 블록 흐름도, 앞에 주사위 셋이 민트빛으로 정렬",
    "흰·남색 장면, 분석 상자 위 유리 구슬 그물이 빛나고 옆에 라벨 없는 둥근 막대 그래프, 오른쪽 빈 화면 컴퓨터",
    "햇살 드는 사무실, 벽 모니터 곡선이 민트빛 정점으로 상승, 책상 위 분석 상자와 색 카드 스마트폰",
    "어두운 광택 바닥 위 분석 상자, 앞의 주사위 셋이 민트·금빛으로 빛나고 금빛 호가 솟음, 뒤로 흐릿한 바이올린과 톱니",
]
ko_motions = [
    "황동 톱니가 천천히 돌고 쉬고 있는 주사위 위로 푸른빛이 스침",
    "톱니가 일정하게 돌고 주사위 주변 푸른 빛 점이 불규칙하게 깜빡임",
    "유리 구슬이 천천히 밝아지고 빛 실이 주사위에서 구슬 쪽으로 반짝임",
    "둥근 막대 여섯이 함께 한 번 밝아지고 회색 돌은 꺼진 채 그대로",
    "다섯 갈래 곡선이 차례로 반짝이고 도시 불빛이 깜빡임",
    "엉킨 산호빛 곡선이 희미하게 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛으로 빛남",
    "그물의 빛 실이 차례로 밝아지고 둥근 막대가 민트빛으로 맥박침",
    "곡선 정점이 밝아지고 폰 카드가 정돈됨",
    "주사위 하나가 한 번 살짝 흔들리다 멈추고 분석 상자가 더 밝아짐",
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
