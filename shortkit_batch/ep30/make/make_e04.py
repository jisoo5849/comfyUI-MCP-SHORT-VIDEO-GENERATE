"""e04 EP.04 이중 슬릿 실험 — scene/motion 기획 생성 (영문판 + 한글판)."""
import json
from pathlib import Path

ID = "e04"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
KIT = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[ID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[ID]["image_style"]

END = "No numbers, letters, or labels anywhere."
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
L = "The camera remains locked off. Nothing enters the frame."
H = "then everything holds still."

# recurring props (identical words every time)
BENCH = "a dark optics bench"
PLATE = "a plain dark metal plate with two narrow vertical openings"
LAMP = "a small round lamp glowing soft blue"
STRIPES = "a soft striped glow of several bright and dark blue bands"
MAG = "a small brass magnifier"
CONSOLE = "a grey instrument console with three smooth brass dials without markings"
QB = "a transparent glass sphere with a small golden arrow inside"
NIGHT = "A research lab desk late at night, lit by one small desk lamp."
TANGLE = "a slim monitor glows soft coral-red with dense tangled abstract wavy shapes that cannot be read"

scenes = [
    f"A dark optics lab at night. On {BENCH} in the upper middle stands {PLATE}, with {LAMP} in front of it. "
    f"Behind the plate, a back screen holds {STRIPES}. {MAG[0].upper() + MAG[1:]} rests at the near edge of the bench, "
    f"waiting. {END}",

    f"Closer view of {PLATE} on {BENCH}. The soft blue light of the small round lamp glows through the two narrow vertical openings "
    f"and paints {STRIPES} across the back screen behind it, like ripples meeting on a calm lake. {END}",

    f"The same {BENCH[2:]} in the dark optics lab. {MAG[0].upper() + MAG[1:]} now rests right beside {PLATE}. "
    f"On the back screen glow only two simple bright blue bands, one behind each opening, with plain calm darkness around them. {END}",

    f"A modern research lab bench in soft blue light. In the upper middle sits {CONSOLE}. Above it, a slim monitor glows "
    f"with one jagged wavy line in soft coral-red that wobbles unevenly across the dark screen. {END}",

    f"The same {CONSOLE[2:]}. On the slim monitor above it, a smooth blue curve now traces the wavy line exactly, and the "
    f"whole screen glows calm mint-green. {QB[0].upper() + QB[1:]} rests on the console beside the dials. {END}",

    f"{NIGHT} In the upper middle {TANGLE}. Beside it rests a small model of {PLATE}, and an empty lab chair is pushed "
    f"back from the desk. {END}",

    f"A bright tidy white lab desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor glows with wordless "
    f"colored rounded blocks stacking into a neat flowchart. In front rests {MAG}. {END}",

    f"A calm white and navy lab. A glowing 3D network of layered spheres floats above {BOX}. Beside it sits {CONSOLE}, "
    f"and a ring of light is almost full. {END}",

    f"A bright modern research lab in daylight. In the upper middle a slim monitor glows with two smooth curves, one blue and "
    f"one gold, lying exactly on top of each other in mint-green light. Below it on the white bench sits {CONSOLE}, all calm. {END}",

    f"The dark optics lab. On {BENCH} in the upper middle stands {BOX}, in front of {PLATE}. The back screen behind glows "
    f"with soft mint-green stripes, and {MAG} rests beside the box. {END}",
]

motions = [
    f"{L} The striped glow on the back screen pulses softly and the small round lamp shimmers, {H}",
    f"{L} The bright and dark bands on the back screen ripple gently like waves on a lake, {H}",
    f"{L} The two bright bands on the back screen glow steadily brighter and the brass magnifier catches a soft glint, {H}",
    f"{L} The coral-red wavy line on the monitor trembles while the brass dials catch faint glints, {H}",
    f"{L} The smooth blue curve settles over the wavy line and the monitor glows brighter mint-green, {H}",
    f"{L} The tangled shapes on the monitor flicker faintly in coral-red and the desk lamp light dims a little, {H}",
    f"{L} The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, {H}",
    f"{L} The layered spheres settle into tidy rows and the ring fills completely with mint-green light, {H}",
    f"{L} The two curves glow brighter together in mint-green and the brass dials catch a calm glint, {H}",
    f"{L} The mint-green stripes on the back screen brighten and the analysis box glows softly once, {H}",
]

scenes_ko = [
    "어두운 광학 실험실, 광학대 위 두 줄 좁은 세로 틈이 난 어두운 금속판과 앞의 푸른 둥근 등, 뒤 스크린에 밝고 어두운 줄무늬, 가장자리에 놋쇠 돋보기",
    "금속판 클로즈업, 푸른 등빛이 두 세로 틈을 지나 뒤 스크린에 호수 물결이 겹친 듯한 여러 줄무늬를 그림",
    "같은 광학대, 놋쇠 돋보기가 금속판 바로 옆에 놓이자 뒤 스크린 줄무늬가 사라지고 밝은 띠 두 줄만 남음(관측)",
    "현대 연구실 작업대, 눈금 없는 놋쇠 다이얼 셋 달린 회색 계기판, 위 모니터에 산호빛 들쭉날쭉 물결선",
    "같은 계기판, 모니터의 매끄러운 푸른 곡선이 물결선을 정확히 따라가며 화면이 민트빛, 옆에 금빛 화살표 유리 구슬",
    "늦은 밤 연구실 책상, 산호빛 모니터에 알 수 없는 뒤엉킨 물결 모양, 옆에 두 틈 금속판 모형, 뒤로 밀린 빈 의자",
    "밝은 흰 실험실 책상 위 민트빛 흰 분석 상자, 옆 모니터에 글자 없는 색 블록이 흐름도로 쌓임, 앞에 놋쇠 돋보기",
    "흰·남색 실험실, 분석 상자 위 입체 다층 구슬 네트워크, 옆 놋쇠 다이얼 계기판, 거의 찬 빛 고리",
    "햇살 드는 연구실, 모니터의 푸른·금빛 두 곡선이 정확히 포개져 민트빛, 아래 흰 작업대에 차분한 계기판",
    "어두운 광학실, 광학대 위 두 틈 금속판 앞에 민트빛 흰 분석 상자, 뒤 스크린은 민트빛 줄무늬, 옆에 놋쇠 돋보기",
]
motions_ko = [
    "뒤 스크린 줄무늬가 은은히 맥박치고 둥근 등이 일렁임",
    "뒤 스크린의 밝고 어두운 줄이 호수 물결처럼 잔잔히 일렁임",
    "밝은 띠 두 줄이 점점 밝아지고 돋보기에 빛이 반짝",
    "산호빛 물결선이 떨리고 놋쇠 다이얼에 빛이 스침",
    "푸른 곡선이 물결선 위에 자리 잡고 화면이 더 밝은 민트빛",
    "모니터의 뒤엉킨 모양이 산호빛으로 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛",
    "구슬이 층층이 정렬되고 빛 고리가 민트빛으로 가득 참",
    "두 곡선이 함께 민트빛으로 밝아지고 다이얼이 차분히 반짝",
    "뒤 스크린 민트빛 줄무늬가 밝아지고 분석 상자가 한 번 빛남",
]

n = len(subs["subs"])
assert len(scenes) == len(motions) == len(scenes_ko) == len(motions_ko) == n
for i, (s, m, sk, mk) in enumerate(zip(scenes, motions, scenes_ko, motions_ko), 1):
    print(f"cut {i}: scene {len(s)} motion {len(m)} | ko {len(sk)} {len(mk)}")
    assert len(sk) <= 130 and len(mk) <= 80, (i, len(sk), len(mk))

for folder, sc, mo in (("plans_ep30_en", scenes, motions), ("plans_ep30", scenes_ko, motions_ko)):
    out = {"title": subs["title"], "image_style": style,
           "cuts": [{"subtitle": t, "scene": a, "motion": b} for t, a, b in zip(subs["subs"], sc, mo)]}
    (KIT / folder).mkdir(parents=True, exist_ok=True)
    (KIT / folder / f"{ID}.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("written", ID)
