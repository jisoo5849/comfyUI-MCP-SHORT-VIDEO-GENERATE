import json
from pathlib import Path

SID = "e11"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
CAM = "The camera remains locked off. Nothing enters the frame. "
ORR = "large antique brass orrery, a clockwork model of the planets"
STUDY = "dark wood-paneled study at night"
SPHERE = "a transparent glass sphere with a small golden arrow inside"
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
PC = "a small desktop computer with a blank softly glowing screen"

scenes = [
    f"A {STUDY}, with a tall window onto a starry sky. On a heavy oak desk in the upper middle stands a {ORR}, perfectly ordered, its polished brass rings and small glossy planet spheres lit by warm gold lamp light. Fine golden dust motes glint in the air, and thin golden orbit lines of light circle each planet.",
    f"Close view of the {ORR} on the heavy oak desk in the {STUDY}. Ahead of every small glossy planet sphere, a fine golden path of light traces exactly where it will travel next, every route already known. Beside it rest an antique brass pocket watch and a small brass magnifier on blank parchment sheets.",
    f"The same {ORR} on the heavy oak desk, now in cool blue light. Its small glossy planet spheres have blurred into soft hazy glows of flickering blue light, and the neat golden orbit lines around them have dissolved into a fuzzy, noisy shimmer, so no path can be traced. The {STUDY} sinks into deep navy shadow.",
    "A dim research lab at night with rain streaking the window over a dark city. In the upper middle, a slim monitor displays one jagged, shaky wave line in soft coral-red, full of rough spikes, with no axes or writing. Beside it on the steel bench sits a small white weather sensor unit with a short antenna and one tiny blue status light.",
    f"Two slim monitors side by side on the dark steel lab bench. The left one, in plain grey light, displays a wobbly, shaky line under a haze of noisy grey specks. The right one displays a smooth calm blue curve, and in front of it {SPHERE} glows steady blue.",
    "A dim research office late at night, lit by one desk lamp. An empty office chair is pushed back from the desk. In the upper middle, a slim monitor displays a dense knot of tangled wavy lines glowing soft coral-red, impossible to read. Blank paper sheets and a small brass magnifier lie scattered on the desk.",
    f"A bright white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor displays wordless colored rounded blocks in a neat flowchart. A small brass magnifier rests in front of the box.",
    f"On a white desk sits {BOX}. Above it floats a ribbon of light that is jagged and coral-red on the left, passes through three thin glowing rings, and flows out smooth and mint-green on the right.",
    f"A calm research lab in morning light. In the upper middle, a slim monitor displays one crisp smooth curve climbing to a bright mint-green peak, with no axes. Below it on the bench sits {BOX}, beside {PC}.",
    f"The {STUDY}. In the upper middle, on the heavy oak desk, sits {BOX}, its mint-green glow clearing a soft blue haze around it. Behind it, in soft focus, stands the {ORR}.",
]
motions = [
    CAM + "The brass rings of the orrery turn slowly in perfect rhythm and the golden dust motes glint as they drift, then everything holds still.",
    CAM + "The orrery turns slowly and the golden paths ahead of each planet sphere glow a little brighter in perfect order, then everything holds still.",
    CAM + "The blue haze around each planet sphere flickers and wavers softly while the orrery itself stays still, then everything holds still.",
    CAM + "Raindrops run slowly down the window and the jagged coral-red line on the monitor flickers, then everything holds still.",
    CAM + "The grey line on the left wobbles slightly while the blue curve on the right stays calm and the glass sphere glows a little brighter, then everything holds still.",
    CAM + "The tangled coral-red lines on the monitor flicker faintly and the lamp light dims a little, then everything holds still.",
    CAM + "The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    CAM + "The mint-green end of the ribbon glows brighter and the three thin rings pulse softly in turn, then everything holds still.",
    CAM + "The mint-green peak of the curve glows brighter and the analysis box pulses softly once, then everything holds still.",
    CAM + "The blue haze fades gently as the analysis box glows brighter mint-green, while the orrery behind stays still, then everything holds still.",
]
ko_scenes = [
    "별이 보이는 창의 어두운 원목 서재, 참나무 책상 위 거대한 황동 태양계 시계 모형이 금빛 조명 속에 완벽히 정돈됨, 금빛 먼지와 궤도 빛줄",
    "책상 위 황동 태양계 모형 클로즈업, 행성 구슬마다 다음 경로가 금빛 선으로 미리 그려짐, 옆에 황동 회중시계와 돋보기, 빈 양피지",
    "같은 모형이 차가운 푸른빛 속, 행성 구슬이 흐릿한 푸른 빛무리로 번지고 금빛 궤도선이 잡음 같은 아른거림으로 흩어짐",
    "비 내리는 밤의 연구실, 모니터에 거친 산호빛 잡음 파형(글자 없음), 강철 작업대 위 작은 흰 기상 센서",
    "나란한 모니터 둘, 왼쪽 회색 화면엔 흔들리는 선과 잡음 점, 오른쪽엔 고요한 푸른 곡선과 앞의 금빛 화살표 유리 구슬",
    "스탠드만 켜진 늦은 밤 연구실, 뒤로 밀린 빈 의자, 모니터에 엉킨 산호빛 곡선, 흩어진 빈 종이와 황동 돋보기",
    "밝은 흰 책상 위 민트빛 분석 상자, 옆 모니터에 글자 없는 색 블록 흐름도, 앞에 황동 돋보기",
    "흰 책상 위 분석 상자, 위로 뜬 빛 리본이 왼쪽은 거친 산호빛, 빛 고리 셋을 지나 오른쪽은 매끈한 민트빛",
    "아침 빛 연구실, 모니터 곡선이 민트빛 정점으로 오름, 작업대 위 분석 상자와 빈 화면 컴퓨터",
    "어두운 원목 서재 책상 위 분석 상자, 민트빛이 주변 푸른 안개를 걷어 냄, 뒤로 흐릿한 황동 태양계 모형",
]
ko_motions = [
    "황동 고리가 일정하게 천천히 돌고 금빛 먼지가 반짝이며 떠다님",
    "모형이 천천히 돌고 행성마다 앞의 금빛 경로가 차례로 밝아짐",
    "행성 주위 푸른 빛무리가 아른거리고 모형은 멈춰 있음",
    "빗방울이 창을 타고 흐르고 산호빛 파형이 깜빡임",
    "왼쪽 회색 선은 흔들리고 오른쪽 푸른 곡선은 고요, 유리 구슬이 밝아짐",
    "엉킨 산호빛 곡선이 희미하게 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛으로 빛남",
    "리본의 민트빛 끝이 밝아지고 빛 고리 셋이 차례로 맥박침",
    "곡선의 민트빛 정점이 밝아지고 분석 상자가 한 번 은은히 빛남",
    "푸른 안개가 옅어지고 분석 상자가 더 밝은 민트빛으로 빛남",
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
