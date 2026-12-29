"""e07 벽을 뚫는 유령, 터널 효과 — 장면·움직임 기획 만들기 (12-21)."""
import json
from pathlib import Path

SID = "e07"
HERE = Path(r"D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
KIT = Path(r"C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
END = "No numbers, letters, or labels anywhere."
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"


def S(t):
    return t + " " + END


def M(t):
    return "The camera remains locked off. Nothing enters the frame. " + t + ", then everything holds still."


subs = json.loads((HERE / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((HERE / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]

SCENES = [
    S("A dark studio with a polished black floor. In the upper middle stands a thick upright slab of frosted glass like a wall. A glowing pale blue glass ball the size of an orange is passing straight through it like a ghost: its soft blue glow shines inside the frosted glass, a faint ghostly trail lingers behind it on the left, and soft ripples of light spread across the slab."),
    S("Macro view in the dark studio. In the upper middle a tiny glowing blue particle of light hovers in front of a tall thin barrier of frosted glass, and soft rippling waves of blue light run from it into the barrier, where a faint matching glow already shines on the far side. Deep navy darkness all around, warm gold rim light on the glass edge."),
    S("A tabletop model in the dark studio: a tall smooth ridge of dark navy stone with a high peak in the upper middle. At its foot on the left rests the glowing pale blue glass ball, and at its foot on the right a matching faint blue glow shines. A soft blue shimmer runs low and level through the inside of the ridge between them, far below the untouched peak."),
    S("Top-down view of a tabletop landscape model of smooth dark navy hills and valleys on a black table in the dark studio. On the left a small coral-red glass ball sits stuck in a shallow dip, a high hill rising beside it. Beyond the hill on the right lies a much deeper valley glowing faint warm gold, unreached."),
    S("The same tabletop landscape model of smooth dark navy hills and valleys in the dark studio. A soft blue shimmer glows through the inside of the high hill, and on the right the glowing pale blue glass ball now rests at the bottom of the deepest valley, which shines bright warm gold. The small coral-red ball still sits in its shallow dip on the left."),
    S("A dim office late at night, lit only by a small desk lamp. In the upper middle a slim monitor displays dense tangled wavy shapes glowing soft coral-red that cannot be read. Below it on the desk sit a row of small brass tuning dials with plain unmarked rims and the small tabletop landscape model, its coral-red ball still stuck in the shallow dip."),
    S("A clean desk in soft morning light. In the upper middle stands " + BOX + ". Beside it a slim monitor displays neat colorful rounded blocks lining up into tidy rows, and the small tabletop landscape model of dark navy hills rests nearby."),
    S("Close view of the desk in soft morning light. In the upper middle stands " + BOX + ". Beside it sits the small tabletop landscape model of dark navy hills, the glowing pale blue glass ball resting at the bottom of its deepest valley, which shines warm gold."),
    S("A bright control room with a wide window over a tidy automated warehouse and a parked, empty forklift. On the desk in the upper middle sits " + BOX + ", beside a slim monitor that displays a smooth curve settling into its lowest point, glowing mint-green."),
    S("The dark studio with the polished black floor. In the upper middle stands the thick upright slab of frosted glass, soft blue ripples of light spreading across it, and on its right side, past the wall, the glowing pale blue glass ball rests beside " + BOX + "."),
]

MOTIONS = [
    M("The blue glow drifts slowly through the frosted slab toward the right and soft ripples of light spread across it"),
    M("The rippling blue waves pass softly through the barrier and the faint glow on the far side brightens"),
    M("The blue shimmer flows level through the ridge, the left glow dims and the right glow brightens"),
    M("The small coral-red ball rocks gently back and forth inside its shallow dip without leaving it"),
    M("The deepest valley glows brighter gold and the blue shimmer inside the hill fades softly"),
    M("The tangled coral-red shapes on the monitor flicker faintly and the lamp glow dims slightly"),
    M("The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green"),
    M("The golden valley of the model glows brighter and the analysis box pulses mint-green in step"),
    M("The mint-green curve on the monitor glows brighter at its lowest point and the warehouse lights brighten softly"),
    M("Soft blue ripples spread across the frosted glass slab and the analysis box brightens mint-green once"),
]

KO_SCENES = [
    "검은 바닥의 어두운 스튜디오, 두꺼운 반투명 유리벽을 푸른 유리 공이 유령처럼 통과 중, 뒤로 희미한 잔상과 빛 물결",
    "어두운 스튜디오 접사, 작은 푸른 빛 입자에서 물결 빛이 얇은 유리 장벽으로 스며들고 건너편에 같은 빛이 희미하게 맺힘",
    "탁상 모형의 높은 남색 돌 능선, 왼쪽 발치 푸른 공과 오른쪽 발치의 희미한 빛, 봉우리 아래 능선 속을 푸른 빛이 수평으로 관통",
    "남색 언덕·골짜기 탁상 지형 모형 탑뷰, 왼쪽 얕은 웅덩이에 갇힌 산호빛 공, 높은 언덕 너머 금빛 깊은 골짜기",
    "같은 지형 모형, 높은 언덕 속에 푸른 빛이 스미고 오른쪽 가장 깊은 금빛 골짜기에 푸른 공이 안착, 산호빛 공은 그대로",
    "늦은 밤 스탠드만 켜진 사무실, 모니터에 산호빛 엉킨 물결, 책상 위 눈금 없는 황동 다이얼들과 공이 갇힌 지형 모형",
    "아침빛 책상 위 민트빛 흰 분석 상자, 옆 모니터에 색 블록이 줄지어 정렬, 곁에 작은 지형 모형",
    "아침빛 책상 위 분석 상자, 옆 지형 모형의 가장 깊은 골짜기에 푸른 공이 놓여 금빛으로 빛남",
    "자동화 창고가 내려다보이는 밝은 관제실, 책상 위 분석 상자와 가장 낮은 지점에 안착하는 민트빛 곡선의 모니터",
    "어두운 스튜디오의 두꺼운 반투명 유리벽에 푸른 빛 물결, 벽 오른쪽 너머에 푸른 공과 분석 상자",
]

KO_MOTIONS = [
    "푸른 빛이 유리벽을 지나 오른쪽으로 천천히 번지고 빛 물결이 퍼짐",
    "물결 빛이 장벽을 부드럽게 통과하고 건너편 빛이 밝아짐",
    "푸른 빛이 능선 속을 수평으로 흐르며 왼쪽은 어두워지고 오른쪽이 밝아짐",
    "산호빛 공이 얕은 웅덩이 안에서만 좌우로 흔들림",
    "가장 깊은 골짜기가 더 밝은 금빛이 되고 언덕 속 푸른 빛은 잦아듦",
    "산호빛 엉킨 무늬가 희미하게 깜빡이고 스탠드 빛이 살짝 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 은은히 빛남",
    "모형의 금빛 골짜기가 밝아지고 분석 상자가 함께 민트빛으로 맥박침",
    "곡선의 가장 낮은 지점이 밝아지고 창고 조명이 부드럽게 밝아짐",
    "유리벽에 푸른 물결 빛이 퍼지고 분석 상자가 한 번 민트빛으로 밝아짐",
]

for lst in (SCENES, MOTIONS, KO_SCENES, KO_MOTIONS):
    assert len(lst) == len(subs["subs"]), len(lst)

for folder, scs, mos in ((KIT / "plans_ep30_en", SCENES, MOTIONS), (KIT / "plans_ep30", KO_SCENES, KO_MOTIONS)):
    folder.mkdir(parents=True, exist_ok=True)
    d = {"title": subs["title"], "image_style": style,
         "cuts": [{"subtitle": s, "scene": a, "motion": b} for s, a, b in zip(subs["subs"], scs, mos)]}
    (folder / f"{SID}.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")

for i, (a, b, c, e) in enumerate(zip(SCENES, MOTIONS, KO_SCENES, KO_MOTIONS), 1):
    print(f"cut {i}: scene {len(a)} motion {len(b)} | ko scene {len(c)} motion {len(e)}")
