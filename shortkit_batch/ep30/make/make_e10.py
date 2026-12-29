"""e10 빙글빙글 도는 동전 — 장면·움직임 기획 만들기 (12-21)."""
import json
from pathlib import Path

SID = "e10"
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
    S("Macro view of a dark marble desk in a quiet room at night, lit by a small brass desk lamp. In the upper middle a polished gold coin, engraved with a simple sun emblem on one side and a crescent moon emblem on the other, spins upright on its edge so fast that it blurs into a glowing golden sphere, with soft light trails curling around it."),
    S("The dark marble desk at night under the small brass desk lamp. On the left the polished gold coin spins upright on its edge in a golden blur. In the upper middle beside it rests a transparent glass sphere with a small golden arrow inside, glowing soft blue and gold, the same round shape as the spinning blur of the coin."),
    S("Close view of the polished gold coin spinning upright on its edge on the dark marble desk. Within its glowing blur the sun emblem and the crescent moon emblem both shine at once, overlapping translucently in mixed gold and silver-blue light. A small brass magnifier rests flat on the marble nearby, untouched."),
    S("The dark marble desk at night. On the left a small desktop computer with a plain grey blank screen sits dim with a faint coral-red glow. In the upper middle the transparent glass sphere with a small golden arrow inside glows bright warm gold, with five smaller glass spheres floating around it in a calm ring, all linked by soft ribbons of light."),
    S("A dim office late at night, lit only by the small brass desk lamp. In the upper middle a slim monitor displays dense tangled wavy shapes glowing soft coral-red that cannot be read. Below it on the dark marble desk lie a tall stack of heavy plain grey binders with blank spines and the polished gold coin, flat and still."),
    S("A bright startup office in daylight. In the upper middle a wall monitor displays colorful rounded app cards in a neat grid. On the desk below sit a smartphone with colorful rounded cards on its screen and a small brass hourglass with golden sand running down. A tall stack of plain grey binders with blank spines is pushed aside to the far edge."),
    S("The dark marble desk in soft morning light. In the upper middle stands " + BOX + ". Beside it a slim monitor displays neat colorful rounded blocks lining up into tidy rows, and the polished gold coin rests flat on the marble in front."),
    S("Close view of the dark marble desk in soft morning light. In the upper middle five small transparent glass spheres with tiny golden arrows inside float above " + BOX + ", arranged in two tidy layers and joined by thin glowing lines."),
    S("A sunlit startup office. In the upper middle a wall monitor displays one smooth curve rising steeply to a bright mint-green peak. Below it on the desk sits " + BOX + ", beside a smartphone with neat colorful rounded cards on its screen."),
    S("The dark marble desk in warm golden light. In the upper middle stands " + BOX + ", and in front of it the polished gold coin spins upright on its edge in a bright golden blur, its sun and moon emblems shimmering together."),
]

MOTIONS = [
    M("The gold coin keeps spinning rapidly on its edge in place, its golden blur glimmering softly"),
    M("The coin spins in place in a golden blur while the golden arrow inside the glass sphere turns slowly"),
    M("The coin keeps spinning in place as the overlapping sun and moon emblems shimmer together"),
    M("The five small glass spheres circle slowly around the bright sphere while the grey computer stays dim"),
    M("The tangled coral-red shapes on the monitor flicker faintly and the lamp glow dims slightly"),
    M("Golden sand trickles down inside the hourglass and the app cards on the wall monitor glow one after another"),
    M("The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green"),
    M("The floating glass spheres turn slowly in their tidy layers and the glowing lines brighten together"),
    M("The rising curve glows brighter at its peak and the phone cards shift into a neater order"),
    M("The gold coin keeps spinning on its edge in place and the analysis box brightens mint-green once"),
]

KO_SCENES = [
    "밤 스탠드 아래 어두운 대리석 책상, 해·초승달 무늬 금화가 세워진 채 빠르게 돌아 금빛 구처럼 번지고 빛 잔상이 감김",
    "대리석 책상 왼쪽에 금빛으로 번지며 도는 금화, 가운데 옆에 금빛 화살표가 든 투명 유리 구슬이 같은 둥근 모양으로 빛남",
    "세워져 도는 금화 클로즈업, 번진 빛 속에 해 무늬와 달 무늬가 금빛·은청빛으로 반투명하게 함께 빛남, 곁에 황동 돋보기",
    "왼쪽 회색 빈 화면 컴퓨터는 희미한 산호빛, 가운데 금빛 화살표 유리 구슬이 환하고 작은 구슬 다섯이 빛 리본으로 둘러쌈",
    "늦은 밤 스탠드만 켜진 사무실, 모니터에 산호빛 엉킨 물결, 대리석 책상에 두꺼운 회색 바인더 더미와 멈춘 금화",
    "밝은 스타트업 사무실, 벽 모니터에 색색 앱 카드, 책상 위 스마트폰과 금빛 모래 모래시계, 회색 바인더 더미는 밀려남",
    "아침빛 대리석 책상 위 민트빛 흰 분석 상자, 옆 모니터에 색 블록이 줄지어 정렬, 앞에 금화가 놓임",
    "아침빛 대리석 책상, 분석 상자 위로 금빛 화살표 유리 구슬 다섯이 두 층으로 떠서 빛 선으로 이어짐",
    "햇살 드는 스타트업 사무실, 벽 모니터에 민트빛으로 가파르게 오르는 곡선, 아래 분석 상자와 앱 카드 스마트폰",
    "금빛 조명의 대리석 책상 위 분석 상자, 앞에서 금화가 세워진 채 돌며 해·달 무늬가 함께 일렁임",
]

KO_MOTIONS = [
    "금화가 제자리에서 빠르게 돌며 금빛 잔상이 반짝임",
    "금화가 제자리에서 돌고 유리 구슬 속 금빛 화살표가 천천히 돎",
    "금화가 계속 돌고 겹친 해·달 무늬가 함께 일렁임",
    "작은 구슬 다섯이 밝은 구슬 둘레를 천천히 돌고 회색 컴퓨터는 어두운 채로",
    "산호빛 엉킨 무늬가 희미하게 깜빡이고 스탠드 빛이 살짝 어두워짐",
    "모래시계 모래가 흘러내리고 벽 모니터의 앱 카드가 차례로 빛남",
    "색 블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 은은히 빛남",
    "떠 있는 유리 구슬들이 층을 지어 천천히 돌고 빛 선이 함께 밝아짐",
    "곡선 꼭대기가 더 밝아지고 휴대폰 카드가 더 가지런히 정렬됨",
    "금화가 제자리에서 계속 돌고 분석 상자가 한 번 민트빛으로 밝아짐",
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
