"""e23 양자머신러닝 (QML) — 장면·움직임 기획 만들기 (12-21)."""
import json
from pathlib import Path

SID = "e23"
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
    S("A bright modern research lab with a long white table. On the left of the upper middle towers a tall stack of six large plain grey storage boxes, heavy and dull. On the right sits a small round white plate holding just five small glowing glass beads, three blue and two gold, bright and clear in soft light."),
    S("Close view of the long white table in the bright research lab. In the upper middle the five small glowing glass beads, three blue and two gold, lie scattered and caught in a loose messy tangle of fine silver wire, their colors mixed up and hard to tell apart."),
    S("The long white table in the research lab, dimmed to soft navy light. In the upper middle a transparent glass sphere with a small golden arrow inside glows warm gold above the five small glowing glass beads in their tangle of fine silver wire, and its light spreads down over them as a delicate glowing net."),
    S("A dark navy space above the long white table. In the upper middle the five small glowing glass beads float freely at different heights, three blue on one side and two gold on the other, and one smooth curved sheet of soft light weaves cleanly between the two colors in three dimensions."),
    S("The long white table in the bright research lab. In the upper middle three items rest side by side, each softly lit: a small white medical monitor displaying one smooth heartbeat line, a polished round silicon wafer with a rainbow sheen, and a short stack of gold coins. One small glowing glass bead rests in front of each."),
    S("The research lab late at night, lit only by a small desk lamp. In the upper middle a slim monitor displays dense tangled wavy shapes glowing soft coral-red that cannot be read. On the white table below lie the five small glowing glass beads, still caught in the loose tangle of fine silver wire."),
    S("The long white table in the research lab in morning light. In the upper middle stands " + BOX + ". Beside it a slim monitor displays neat colorful rounded blocks lining up into tidy rows, the small white plate of five beads nearby."),
    S("Close view of the white table in morning light. In the upper middle stands " + BOX + ", and above it the five small glowing glass beads float in a calm neat arc, three blue and two gold, a smooth curved sheet of soft light between the colors."),
    S("The bright research lab in daylight. On the white table in the upper middle sits " + BOX + ", beside a slim monitor that displays one smooth mint-green curve rising steadily to a bright peak. The tall stack of plain grey storage boxes stands dim far behind."),
    S("The bright research lab at golden hour. In the upper middle stands " + BOX + ", beside a blank softly glowing slim monitor. In front of it the small round white plate holds the five small glowing glass beads, shining bright."),
]

MOTIONS = [
    M("The five small beads glow brighter one by one while the grey stack of boxes stays dull"),
    M("The tangled silver wire glints softly and the trapped beads flicker faintly"),
    M("The golden glow of the sphere brightens and the delicate light net spreads softly over the beads"),
    M("The curved sheet of light shimmers and the five beads turn slowly in place"),
    M("The heartbeat line pulses softly, the wafer gleams and the three small beads glow in turn"),
    M("The tangled coral-red shapes on the monitor flicker faintly and the lamp glow dims slightly"),
    M("The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green"),
    M("The five floating beads glow brighter and the curved sheet of light shimmers softly"),
    M("The mint-green curve on the monitor glows brighter at its peak and the analysis box pulses softly once"),
    M("The five beads sparkle softly and the analysis box brightens mint-green once"),
]

KO_SCENES = [
    "밝은 연구실 흰 탁자, 왼쪽에 무겁고 칙칙한 회색 보관 상자 여섯 개 더미, 오른쪽 작은 흰 접시에 빛나는 유리 구슬 다섯",
    "흰 탁자 클로즈업, 푸른 셋·금빛 둘 유리 구슬 다섯이 가는 은빛 철사에 어지럽게 엉켜 색 구분이 어려움",
    "남색으로 어두워진 탁자, 금빛 화살표 유리 구슬이 엉킨 구슬들 위에서 빛나며 섬세한 빛 그물을 펼침",
    "남색 공간에 구슬 다섯이 높이를 달리해 떠 있고, 푸른 셋과 금빛 둘 사이로 매끄러운 곡면 빛이 입체로 지나감",
    "흰 탁자 위 심박 곡선의 작은 의료 모니터, 무지갯빛 실리콘 웨이퍼, 금화 더미가 나란히, 각각 앞에 빛나는 구슬",
    "늦은 밤 스탠드만 켜진 연구실, 모니터에 산호빛 엉킨 물결, 탁자 위 은빛 철사에 엉킨 구슬 다섯",
    "아침빛 흰 탁자 위 민트빛 흰 분석 상자, 옆 모니터에 색 블록이 줄지어 정렬, 곁에 구슬 다섯 접시",
    "아침빛 탁자, 분석 상자 위로 구슬 다섯이 단정한 호를 그리며 떠 있고 색 사이에 곡면 빛",
    "밝은 연구실 흰 탁자 위 분석 상자와 민트빛으로 꾸준히 오르는 곡선의 모니터, 뒤에 흐릿한 회색 상자 더미",
    "황금빛 연구실, 분석 상자와 빈 화면 모니터, 앞 흰 접시에 환히 빛나는 구슬 다섯",
]

KO_MOTIONS = [
    "구슬 다섯이 하나씩 더 밝아지고 회색 상자 더미는 칙칙한 채로",
    "엉킨 은빛 철사가 반짝이고 갇힌 구슬이 희미하게 깜빡임",
    "구슬의 금빛이 밝아지고 섬세한 빛 그물이 구슬 위로 퍼짐",
    "곡면 빛이 일렁이고 구슬 다섯이 제자리에서 천천히 돎",
    "심박 곡선이 은은히 뛰고 웨이퍼가 반짝이며 구슬 셋이 차례로 빛남",
    "산호빛 엉킨 무늬가 희미하게 깜빡이고 스탠드 빛이 살짝 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 은은히 빛남",
    "떠 있는 구슬 다섯이 밝아지고 곡면 빛이 은은히 일렁임",
    "곡선 꼭대기가 민트빛으로 밝아지고 분석 상자가 한 번 맥박침",
    "구슬 다섯이 반짝이고 분석 상자가 한 번 민트빛으로 밝아짐",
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
