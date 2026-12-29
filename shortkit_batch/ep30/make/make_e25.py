"""e25 변분 양자 알고리즘 (VQE) — 장면·움직임 기획 만들기 (12-21)."""
import json
from pathlib import Path

SID = "e25"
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
    S("A quiet mountain research lab at dawn. Through its wide window in the upper middle stretch layer after layer of misty mountain ridges, thick white fog filling the valleys between them, and far below in one deep hidden valley a faint warm gold glow shows through the fog. The edge of a dark lab desk sits in the foreground."),
    S("The dark desk in the quiet mountain research lab, misty ridges through the wide window behind. In the upper middle lies a tabletop landscape model of smooth clear blue glass ridges and valleys with thin mist over it. On its left rim rests a small molecular model of glossy spheres joined by short silver links, and on its right rim a plain silver coin-cell battery."),
    S("Macro view of the tabletop landscape model of smooth clear blue glass ridges and valleys. In the upper middle the small molecular model of glossy spheres joined by short silver links rests calmly at the very bottom of the deepest valley, settled and still, glowing a steady warm gold, while the high ridges around it stay cool blue."),
    S("The dark desk in the quiet mountain research lab. On the left a small desktop computer with a plain grey blank screen glows soft coral-red. In the upper middle, on the tabletop landscape model of smooth clear blue glass ridges and valleys, a small coral-red glass ball sits on a high ledge of a slope, far from the deepest valley, which stays dark."),
    S("The tabletop landscape model of smooth clear blue glass ridges and valleys in the dim lab. Above it in the upper middle floats a transparent glass sphere with a small golden arrow inside, and fine points of soft light spread down the glass slopes from it, gathering at the deepest valley, which now shines bright warm gold."),
    S("The quiet mountain research lab late at night, lit only by a small desk lamp, the wide window dark. In the upper middle a slim monitor displays dense tangled wavy shapes glowing soft coral-red that cannot be read. Beside it on the desk sit the small molecular model of glossy spheres and the plain silver coin-cell battery."),
    S("The desk in the quiet mountain research lab in soft morning light. In the upper middle stands " + BOX + ". Beside it a slim monitor displays neat colorful rounded blocks lining up into tidy rows, the glass landscape model nearby."),
    S("Close view of the desk in soft morning light. In the upper middle stands " + BOX + ". Beside it lies the glass landscape model, the small molecular model of glossy spheres resting at the bottom of its deepest valley, glowing warm gold."),
    S("The quiet mountain research lab in bright daylight, sunlit ridges through the wide window. On the desk in the upper middle sits " + BOX + ", beside a slim monitor that displays one smooth mint-green curve rising steadily to a bright peak."),
    S("The quiet mountain research lab at sunrise, the fog lifting from the ridges through the wide window. On the desk in the upper middle stands " + BOX + ", beside the glass landscape model with the small molecular model resting in its deepest valley, glowing gold."),
]

MOTIONS = [
    M("The fog drifts slowly between the ridges and the faint gold glow in the deep valley pulses softly"),
    M("Thin mist drifts slowly over the glass landscape model and its deepest valley glows faint gold"),
    M("The molecular model glows a steady warm gold and thin mist drifts slowly around the ridges"),
    M("The coral-red ball rocks unsteadily on its high ledge and the grey computer screen flickers coral-red"),
    M("The golden arrow inside the floating sphere turns slowly and the deepest valley glows brighter gold"),
    M("The tangled coral-red shapes on the monitor flicker faintly and the lamp glow dims slightly"),
    M("The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green"),
    M("The golden glow in the deepest valley brightens and the analysis box pulses mint-green in step"),
    M("Sunlight brightens softly over the distant ridges and the mint-green curve glows brighter at its peak"),
    M("The fog outside thins slowly and the analysis box brightens mint-green once"),
]

KO_SCENES = [
    "새벽 산속 연구실 넓은 창 너머 겹겹의 안개 낀 산맥, 골짜기마다 짙은 안개, 깊이 숨은 골짜기 하나에 희미한 금빛",
    "창밖 안개 산맥을 등진 책상 위 맑은 푸른 유리 산맥 모형, 왼쪽 가장자리에 분자 모형, 오른쪽에 무늬 없는 은색 동전형 전지",
    "유리 산맥 모형 접사, 가장 깊은 골짜기 바닥에 분자 모형이 편안히 안착해 따뜻한 금빛, 주변 능선은 푸른빛",
    "왼쪽 회색 빈 화면 컴퓨터는 산호빛, 가운데 유리 산맥 모형의 높은 비탈 턱에 산호빛 공이 걸려 있고 깊은 골짜기는 어두움",
    "어두운 연구실 유리 산맥 모형 위 금빛 화살표 유리 구슬, 빛 점들이 비탈을 따라 퍼져 가장 깊은 골짜기에 모여 금빛",
    "늦은 밤 스탠드만 켜진 연구실, 모니터에 산호빛 엉킨 물결, 옆에 분자 모형과 은색 동전형 전지",
    "아침빛 산속 연구실 책상 위 민트빛 흰 분석 상자, 옆 모니터에 색 블록이 줄지어 정렬, 곁에 유리 산맥 모형",
    "아침빛 책상 위 분석 상자, 옆 유리 산맥 모형의 가장 깊은 골짜기에 분자 모형이 금빛으로 안착",
    "햇살 가득한 산속 연구실, 책상 위 분석 상자와 민트빛으로 꾸준히 오르는 곡선의 모니터",
    "해 뜨는 연구실 창밖 능선의 안개가 걷히고, 책상 위 분석 상자와 깊은 골짜기에 분자 모형이 금빛으로 놓인 유리 모형",
]

KO_MOTIONS = [
    "안개가 능선 사이로 천천히 흐르고 깊은 골짜기 금빛이 은은히 맥박침",
    "옅은 안개가 유리 모형 위로 흐르고 가장 깊은 골짜기가 희미한 금빛",
    "분자 모형이 고요한 금빛으로 빛나고 옅은 안개가 능선 주위를 흐름",
    "산호빛 공이 높은 턱에서 불안하게 흔들리고 회색 화면이 산호빛으로 깜빡임",
    "구슬 속 금빛 화살표가 천천히 돌고 가장 깊은 골짜기가 더 밝은 금빛",
    "산호빛 엉킨 무늬가 희미하게 깜빡이고 스탠드 빛이 살짝 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 은은히 빛남",
    "깊은 골짜기 금빛이 밝아지고 분석 상자가 함께 민트빛으로 맥박침",
    "먼 능선 위 햇살이 밝아지고 곡선 꼭대기가 민트빛으로 더 밝아짐",
    "창밖 안개가 천천히 옅어지고 분석 상자가 한 번 민트빛으로 밝아짐",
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
