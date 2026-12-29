"""e15 나비효과와 슈퍼컴퓨터의 한계 — 장면·움직임 기획 만들기 (12-21)."""
import json
from pathlib import Path

SID = "e15"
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
    S("A modern climate research room at dusk with a wide window overlooking a dark sea. On the white desk in the upper middle stands a small potted green plant, and on one broad leaf rests a single small blue butterfly with its wings half open. Through the window, far away over the sea, tall storm clouds tower and swirl with soft distant flashes of light."),
    S("Macro close view of the single small blue butterfly resting on a broad leaf of the small potted green plant on the white desk, its delicate wings sharp in the upper middle. Behind it, softly out of focus through the wide window, a vast spiral of storm clouds turns over the dark sea, enormous next to the tiny wings."),
    S("The wide window of the modern climate research room at night. Outside, beneath distant storm clouds, the glowing lights of a city power grid and a row of wind turbines on dark hills stretch to the horizon. In the upper middle, in front of the window, a floating glass panel holds a tangled web of thin blue lines joining a few glowing dots."),
    S("A long aisle of a dark data center lined with tall server racks, their small status lights glowing soft coral-red. In the upper middle at the end of the aisle, a slim monitor displays one jagged line that wavers wildly in soft coral-red, while every rack glows hot and overloaded in the dim navy light."),
    S("The white desk in the modern climate research room by the wide window. In the upper middle a transparent glass sphere with a small golden arrow inside glows warm gold, ringed by five smaller glass spheres joined by thin glowing threads in one calm circle. Behind them a slim monitor displays one smooth steady curve glowing mint-green."),
    S("The white desk in the modern climate research room late at night, lit only by a small desk lamp, distant storm clouds in the dark wide window. In the upper middle a slim monitor displays dense tangled wavy shapes glowing soft coral-red that cannot be read. Beside it lie crumpled blank paper sheets and the small potted green plant."),
    S("The white desk in the modern climate research room in morning light, the storm clouds outside the wide window thinning. In the upper middle stands " + BOX + ". Beside it a slim monitor displays neat colorful rounded blocks lining up into tidy rows."),
    S("Close view of the white desk in soft morning light. In the upper middle stands " + BOX + ", and above it floats a glass panel where tangled blue curves smooth out into calm parallel waves. The small potted green plant sits nearby."),
    S("The modern climate research room in bright daylight, a clear sky over the sea and wind turbines on green hills through the wide window. On the white desk sits " + BOX + ", beside a slim monitor that displays one smooth curve rising steadily, glowing mint-green."),
    S("The climate research room at calm golden dusk. On the white desk in the upper middle stands " + BOX + ", beside a blank softly glowing slim monitor. Next to it the single small blue butterfly rests on a broad leaf of the small potted green plant."),
]

MOTIONS = [
    M("The butterfly slowly opens and closes its wings once while the distant storm clouds drift and flicker softly"),
    M("The butterfly's wings tremble gently once while the vast cloud spiral far behind turns slowly"),
    M("The city grid lights twinkle softly, the distant wind turbines turn slowly and the blue lines on the panel pulse"),
    M("The coral-red status lights blink faster and the jagged line on the monitor trembles"),
    M("The small glass spheres turn slowly together and the mint-green curve on the monitor glows steadily brighter"),
    M("The tangled coral-red shapes on the monitor flicker faintly and the lamp glow dims slightly"),
    M("The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green"),
    M("The blue curves on the floating panel smooth out into calm waves and the analysis box glows mint-green"),
    M("The distant wind turbines turn slowly and the mint-green curve on the monitor glows brighter at its peak"),
    M("The butterfly slowly opens its wings once and the analysis box brightens mint-green"),
]

KO_SCENES = [
    "해 질 녘 바다가 보이는 기후 연구실, 흰 책상 위 화분 잎에 앉은 작은 파란 나비 한 마리, 창밖 먼바다에 거대한 폭풍 구름",
    "화분 잎 위 작은 파란 나비 접사, 뒤로 흐릿한 창밖 바다 위 거대한 소용돌이 구름이 작은 날개와 대비됨",
    "밤의 기후 연구실 창밖 폭풍 구름 아래 도시 전력망 불빛과 풍력 발전기, 창 앞 유리판에 엉킨 푸른 선과 빛 점",
    "어두운 데이터센터 통로의 서버 랙에 산호빛 표시등, 끝의 모니터에 크게 요동치는 산호빛 들쭉날쭉한 선",
    "창가 흰 책상, 금빛 화살표 유리 구슬을 작은 구슬 다섯이 빛 실로 둥글게 둘러쌈, 뒤 모니터에 민트빛 안정된 곡선",
    "늦은 밤 스탠드만 켜진 흰 책상, 모니터에 산호빛 엉킨 물결, 옆에 구겨진 빈 종이와 화분, 창밖 먼 폭풍",
    "아침빛 연구실 흰 책상 위 민트빛 흰 분석 상자, 옆 모니터에 색 블록이 줄지어 정렬, 창밖 구름이 걷힘",
    "아침빛 책상 위 분석 상자, 그 위 떠 있는 유리판에서 엉킨 푸른 곡선이 나란한 물결로 정돈됨, 곁에 화분",
    "맑은 바다와 언덕 풍력 발전기가 보이는 창가, 흰 책상 위 분석 상자와 민트빛으로 오르는 곡선의 모니터",
    "황금빛 노을의 연구실, 흰 책상 위 분석 상자와 빈 화면 모니터, 곁의 화분 잎에 파란 나비 한 마리",
]

KO_MOTIONS = [
    "나비가 날개를 한 번 천천히 접었다 펴고 먼 폭풍 구름이 흘러가며 번쩍임",
    "나비 날개가 한 번 살짝 떨리고 뒤의 거대한 구름 소용돌이가 천천히 돎",
    "전력망 불빛이 반짝이고 풍력 발전기가 천천히 돌며 유리판 선이 맥박침",
    "산호빛 표시등이 빨라지고 모니터의 들쭉날쭉한 선이 떨림",
    "작은 구슬들이 함께 천천히 돌고 민트빛 곡선이 점점 밝아짐",
    "산호빛 엉킨 무늬가 희미하게 깜빡이고 스탠드 빛이 살짝 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 은은히 빛남",
    "유리판의 푸른 곡선이 잔잔한 물결로 정돈되고 분석 상자가 민트빛으로 빛남",
    "풍력 발전기가 천천히 돌고 곡선 꼭대기가 민트빛으로 더 밝아짐",
    "나비가 날개를 한 번 천천히 펴고 분석 상자가 민트빛으로 밝아짐",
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
