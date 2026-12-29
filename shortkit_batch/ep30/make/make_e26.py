"""e26 양자 기반 신약 후보물질 발굴 — 장면·움직임 기획 만들기 (12-21)."""
import json
from pathlib import Path

SID = "e26"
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
    S("A clean white pharmaceutical lab in cool blue light. In the upper middle a single translucent blue-and-white capsule rests on a small white pedestal, glowing softly. On its left stands a tall brass hourglass full of golden sand, and on its right rise five tall stacks of gold coins, the long years and huge cost behind one new medicine."),
    S("A long white lab bench in the clean pharmaceutical lab. In the upper middle stand six small molecular models of glossy spheres joined by short silver links, each on its own small white pedestal in a neat row. Five of them glow soft coral-red as failed attempts, and only one at the far end glows faint blue."),
    S("The clean white pharmaceutical lab. On the left a small desktop computer with a plain grey blank screen sits dim. In the upper middle a small molecular model of glossy blue and white spheres floats beside a larger lumpy pale-gold protein model with a deep pocket, sitting crooked and not fitting into the pocket, a soft coral-red glow where they meet."),
    S("Close view in the clean white pharmaceutical lab. In the upper middle the molecular model of glossy blue and white spheres joined by short silver links floats in soft blue light, each sphere outlined by a fine precise glow. Beside it a transparent glass sphere with a small golden arrow inside glows warm gold on a small white pedestal."),
    S("The long white lab bench with the six small molecular models on white pedestals. Only the one in the middle glows bright mint-green as the promising candidate, while the others fade to plain grey. Beside the row stand a much smaller brass hourglass and just one short stack of gold coins."),
    S("The clean pharmaceutical lab late at night, lit only by a small desk lamp. In the upper middle a slim monitor displays dense tangled wavy shapes glowing soft coral-red that cannot be read. Beside it on the white desk the molecular model of glossy spheres sits dim on its small white pedestal."),
    S("A white desk in the clean pharmaceutical lab in soft morning light. In the upper middle stands " + BOX + ". Beside it a slim monitor displays neat colorful rounded blocks lining up into tidy rows, next to the molecular model of glossy spheres."),
    S("Close view of the white lab desk. In the upper middle stands " + BOX + ". Beside it on a small white pedestal one molecular model of glossy spheres glows bright mint-green as the chosen candidate, a small brass magnifier resting nearby."),
    S("The bright clean pharmaceutical lab in daylight. On the white desk in the upper middle sits " + BOX + ", beside a slim monitor that displays one smooth curve rising steadily, glowing mint-green. The translucent blue-and-white capsule rests in front."),
    S("The pharmaceutical lab in warm morning sunlight. In the upper middle stands " + BOX + ", beside a blank softly glowing slim monitor. In front of it the translucent blue-and-white capsule glows on its small white pedestal next to the small brass hourglass."),
]

MOTIONS = [
    M("Golden sand trickles slowly through the tall hourglass and the capsule glows softly"),
    M("The coral-red glows pulse one after another along the row while the single blue model stays faint"),
    M("The coral-red glow between the two models flickers softly while the grey computer screen stays dim"),
    M("A soft blue glow passes across the molecular model sphere by sphere and the golden arrow turns slowly"),
    M("The mint-green candidate model glows brighter while the grey models dim further"),
    M("The tangled coral-red shapes on the monitor flicker faintly and the lamp glow dims slightly"),
    M("The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green"),
    M("The chosen molecular model glows brighter mint-green and the analysis box pulses softly in step"),
    M("The mint-green curve on the monitor glows brighter at its peak and the capsule shines softly"),
    M("The capsule glows warm gold and the analysis box brightens mint-green once"),
]

KO_SCENES = [
    "깨끗한 흰 제약 연구실, 받침대 위 반투명 청백 캡슐 하나, 왼쪽 큰 황동 모래시계와 오른쪽 높은 금화 더미 다섯(긴 시간·큰 비용)",
    "흰 실험대 위 받침대에 줄지은 분자 모형 여섯, 다섯은 실패의 산호빛, 끝의 하나만 희미한 푸른빛",
    "왼쪽 회색 빈 화면 컴퓨터는 어둡고, 가운데 작은 분자 모형이 큰 금빛 단백질 모형의 홈에 비뚤게 안 맞아 산호빛",
    "푸른빛 속 떠 있는 분자 모형의 구슬 하나하나가 정밀한 빛 윤곽으로 빛나고, 옆에 금빛 화살표 유리 구슬",
    "실험대의 분자 모형 여섯 중 가운데 하나만 민트빛 유망 후보, 나머지는 회색, 옆에 작아진 모래시계와 금화 한 더미",
    "늦은 밤 스탠드만 켜진 제약 연구실, 모니터에 산호빛 엉킨 물결, 흰 책상 위 어두운 분자 모형",
    "아침빛 제약 연구실 흰 책상 위 민트빛 흰 분석 상자, 옆 모니터에 색 블록이 줄지어 정렬, 곁에 분자 모형",
    "흰 책상 위 분석 상자, 옆 받침대에 선택된 분자 모형 하나가 민트빛으로 빛나고 황동 돋보기가 놓임",
    "밝은 제약 연구실, 흰 책상 위 분석 상자와 민트빛으로 꾸준히 오르는 곡선의 모니터, 앞에 청백 캡슐",
    "따스한 아침 햇살의 연구실, 분석 상자와 빈 화면 모니터, 앞에 빛나는 청백 캡슐과 작은 황동 모래시계",
]

KO_MOTIONS = [
    "모래시계의 금빛 모래가 천천히 흐르고 캡슐이 은은히 빛남",
    "산호빛이 줄을 따라 차례로 맥박치고 푸른 모형 하나는 희미한 채로",
    "두 모형 사이 산호빛이 깜빡이고 회색 화면은 어두운 채로",
    "푸른 빛이 분자 구슬을 하나씩 훑고 금빛 화살표가 천천히 돎",
    "민트빛 후보가 더 밝아지고 회색 모형들은 더 어두워짐",
    "산호빛 엉킨 무늬가 희미하게 깜빡이고 스탠드 빛이 살짝 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 은은히 빛남",
    "선택된 분자 모형이 민트빛으로 밝아지고 분석 상자가 함께 맥박침",
    "곡선 꼭대기가 민트빛으로 밝아지고 캡슐이 은은히 빛남",
    "캡슐이 금빛으로 빛나고 분석 상자가 한 번 민트빛으로 밝아짐",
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
