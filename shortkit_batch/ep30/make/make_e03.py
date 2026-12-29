"""e03 도깨비 같은 원격 작용 — 장면·움직임 기획 만들기 (12-21)."""
import json
from pathlib import Path

SID = "e03"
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
    S("A dark wooden study at night, wide view. On the old oak desk in the upper middle a clear glass sphere glowing soft blue rests on a small brass stand. Far across the room, on the sill of the tall moonlit window, the matching clear glass sphere rests on its own small brass stand, a starry night sky beyond it. Both spheres flare warm gold at the very same instant."),
    S("Close view of the old oak desk in the dark wooden study at night. In the upper middle a small polished violin rests beside interlocking brass clockwork gears. Behind them, softly out of focus, the two matching clear glass spheres glow soft blue at opposite ends of the room, one on the desk and one on the sill of the tall moonlit window, in eerie pale moonlight."),
    S("The dark wooden study at night. In the upper middle the two matching clear glass spheres glowing soft blue sit far apart, one on its small brass stand on the old oak desk and one on the sill of the tall moonlit window, joined across the dark room by a thin glowing golden thread that hangs in a long gentle curve through the air between them."),
    S("Close view of the old oak desk in the dark wooden study at night. In the upper middle a slim monitor displays a loose scatter of soft white dots on a dark navy field, and between a few of them run very faint thin golden threads, almost hidden. Beside the monitor the clear glass sphere glowing soft blue rests on its small brass stand."),
    S("The old oak desk in the dark wooden study at night. On the left a small desktop computer with a plain grey blank screen sits dim. In the upper middle a transparent glass sphere with a small golden arrow inside glows warm gold, and above it a floating dark glass panel holds a loose scatter of soft white dots, now linked by bright thin golden threads into one clear shape."),
    S("The old oak desk in the dark wooden study late at night, lit only by a small brass desk lamp. In the upper middle a slim monitor displays dense tangled wavy shapes glowing soft coral-red that cannot be read. In front of it on the desk lies a messy knotted ball of thin golden thread, and the clear glass sphere on its small brass stand glows only faintly."),
    S("The old oak desk in the wooden study in soft dawn light. In the upper middle stands " + BOX + ". Beside it a slim monitor displays neat colorful rounded blocks lining up into tidy rows. The clear glass sphere glowing soft blue rests nearby."),
    S("The old oak desk in the wooden study in soft dawn light. In the upper middle five small clear glass spheres float above " + BOX + ", joined to one another by thin glowing golden threads into one neat web. The tall window glows pale blue behind."),
    S("A sunlit corner of the wooden study by the tall window. On the old oak desk sits " + BOX + ". Beside it in the upper middle a slim monitor displays one smooth curve rising steadily to a bright peak, glowing mint-green."),
    S("The dark wooden study at night. On the old oak desk in the upper middle rests " + BOX + ", beside a blank softly glowing slim monitor. A thin glowing golden thread runs from the glass sphere on the moonlit windowsill to the box and on to its twin on the desk."),
]

MOTIONS = [
    M("Both glass spheres flare warm gold at exactly the same moment and the glow fades back to soft blue together"),
    M("The brass clockwork gears turn slowly while the two distant glass spheres pulse soft blue in perfect step"),
    M("The thin golden thread shimmers softly from one sphere to the other and both spheres pulse together"),
    M("The faint golden threads between the white dots on the monitor brighten one at a time"),
    M("The golden threads across the floating panel brighten one after another while the grey computer screen stays dim"),
    M("The tangled coral-red shapes on the monitor flicker faintly and the desk lamp glow dims slightly"),
    M("The colorful rounded blocks on the monitor settle into place one by one and the analysis box glows softly mint-green"),
    M("The five floating glass spheres turn slowly and the golden threads between them brighten together"),
    M("The mint-green curve on the monitor glows brighter at its peak and the analysis box pulses softly once"),
    M("The golden thread shimmers along its whole length and the analysis box brightens mint-green once"),
]

KO_SCENES = [
    "밤의 어두운 원목 서재, 책상 위 푸른 유리 구슬과 멀리 달빛 창턱 위 같은 구슬이 같은 순간 금빛으로 번쩍임",
    "원목 책상 위 작은 바이올린과 맞물린 황동 톱니바퀴, 뒤로 방 양 끝의 두 유리 구슬이 으스스한 달빛 속 푸르게 빛남",
    "책상과 달빛 창턱에 멀리 떨어진 두 유리 구슬이 어두운 방을 가로지르는 가는 금빛 실로 이어짐",
    "책상 위 얇은 모니터에 흩어진 흰 점들, 몇몇 사이에 거의 숨은 희미한 금빛 실, 옆에 푸른 유리 구슬",
    "왼쪽 회색 빈 화면 컴퓨터는 어둡고, 가운데 금빛 화살표 유리 구슬 위 떠 있는 유리판의 흰 점들이 금빛 실로 이어짐",
    "늦은 밤 스탠드만 켜진 책상, 모니터에 읽을 수 없는 산호빛 엉킨 물결, 앞에 엉킨 금빛 실 뭉치, 구슬은 희미함",
    "새벽빛 서재 책상 위 민트빛 흰 분석 상자, 옆 모니터에 색 블록이 줄지어 정렬, 곁에 푸른 유리 구슬",
    "새벽빛 책상, 분석 상자 위에 작은 유리 구슬 다섯 개가 떠서 금빛 실로 그물처럼 이어짐",
    "햇살 드는 서재 창가 책상 위 분석 상자, 옆 모니터에 민트빛으로 꾸준히 오르는 곡선",
    "밤의 서재, 책상 위 분석 상자와 빈 화면 모니터, 창턱 구슬에서 상자를 거쳐 책상 구슬까지 금빛 실이 이어짐",
]

KO_MOTIONS = [
    "두 구슬이 동시에 금빛으로 번쩍이고 함께 푸른빛으로 돌아옴",
    "황동 톱니가 천천히 돌고 먼 두 구슬이 박자 맞춰 맥박침",
    "금빛 실이 끝에서 끝까지 일렁이고 두 구슬이 함께 맥박침",
    "모니터 흰 점 사이 희미한 금빛 실이 하나씩 밝아짐",
    "유리판의 금빛 실이 차례로 밝아지고 회색 화면은 어두운 채로",
    "산호빛 엉킨 무늬가 희미하게 깜빡이고 스탠드 빛이 살짝 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 은은히 빛남",
    "떠 있는 구슬 다섯이 천천히 돌고 금빛 실이 함께 밝아짐",
    "곡선 꼭대기가 더 밝아지고 분석 상자가 한 번 은은히 맥박침",
    "금빛 실 전체가 일렁이고 분석 상자가 한 번 민트빛으로 밝아짐",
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
