"""e08 EP.08 리처드 파인만의 예언 — scene/motion 기획 생성 (영문판 + 한글판)."""
import json
from pathlib import Path

ID = "e08"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
KIT = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[ID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[ID]["image_style"]

END = "No numbers, letters, or labels anywhere."
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
L = "The camera remains locked off. Nothing enters the frame."
H = "then everything holds still."

# recurring props (identical words every time)
SYM = "a pair of small bongo drums beside a chalk-dusted dark slate board that is completely blank"
MOL = "a glossy ball-and-stick molecule model of blue and white spheres"
QB = "a transparent glass sphere with a small golden arrow inside"
ROOM = "a quiet old university lecture room lit by one warm golden spotlight"

scenes = [
    f"{ROOM[0].upper() + ROOM[1:]}, at dusk. In the upper middle stands {SYM}, resting on a low wooden stage. "
    f"Rows of empty wooden seats fade into deep navy shadow in the foreground, and fine chalk dust floats slowly in the warm light. {END}",

    f"Closer view of {SYM}, under the same warm golden spotlight. On the wooden ledge below the board rest a fresh green leaf "
    f"holding one clear round dewdrop and {QB}, side by side, both glowing faintly blue and gold with the same soft light. {END}",

    f"Macro shot of a clean glass laboratory bench in soft blue light. In the upper middle floats {MOL}, next to a twisted "
    f"translucent blue ribbon model of a protein. A faint haze of blue and gold light surrounds both models like a tiny glowing cloud. {END}",

    f"A plain grey office desk under dull grey light. In the upper middle sits a small desktop computer whose screen glows plain grey, "
    f"with one thin ring of light barely started. Beside it rests {MOL}, unlit. A thin layer of dust covers the desk and a few dry "
    f"brown leaves lie nearby, as if seasons have passed. {END}",

    f"A deep navy space. In the upper middle floats {MOL}, wrapped by soft ribbons of blue and gold light that trace every sphere "
    f"exactly. Beside it floats {QB}, glowing softly mint-green, and the molecule answers with the same calm mint-green glow. {END}",

    f"A bio lab desk late at night, lit by one small desk lamp. In the upper middle a slim monitor glows soft coral-red with dense "
    f"tangled abstract wavy shapes that cannot be read. In front of it stand a white microscope and {MOL}, and an empty lab chair "
    f"is pushed back from the desk. {END}",

    f"A bright tidy white lab desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor glows with wordless "
    f"colored rounded blocks stacking into a neat flowchart. In front rests {MOL}. {END}",

    f"A calm white and navy lab. A glowing 3D network of layered spheres floats above {BOX}. Beside it, {MOL} glows soft mint-green, "
    f"and a ring of light next to them is almost full. {END}",

    f"A bright modern bio lab in daylight. On a white bench in the upper middle stand three glossy ball-and-stick molecule models in "
    f"a row; the middle one glows mint-green while the other two stay plain grey. Behind them a slim monitor glows with one smooth "
    f"curve rising to a bright peak. {END}",

    f"The old lecture room under one warm golden spotlight. In the back stands {SYM}. In front, on a wooden table in the "
    f"upper middle, stands {BOX}. {END}",
]

motions = [
    f"{L} Chalk dust drifts slowly through the warm spotlight and the light on the blank slate board brightens gently, {H}",
    f"{L} The glass sphere and the dewdrop glow brighter together and the golden arrow turns slightly, {H}",
    f"{L} The molecule model turns slowly and the blue and gold haze around it pulses softly, {H}",
    f"{L} The grey ring on the screen creeps forward only a tiny step and dust drifts in the dull light, {H}",
    f"{L} The light ribbons glide around the molecule and both glow mint-green in the same rhythm, {H}",
    f"{L} The tangled shapes on the monitor flicker faintly in coral-red and the desk lamp light dims a little, {H}",
    f"{L} The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, {H}",
    f"{L} The layered spheres settle into tidy rows and the ring fills completely with mint-green light, {H}",
    f"{L} The middle molecule glows brighter mint-green and the peak of the curve on the monitor shines, {H}",
    f"{L} The warm spotlight brightens on the blank slate board and the analysis box glows mint-green once, {H}",
]

scenes_ko = [
    "해 질 녘 조용한 옛 대학 강의실, 금빛 스포트라이트 아래 작은 봉고 드럼 한 쌍과 분필 가루 묻은 텅 빈 칠판, 앞쪽 빈 나무 의자들",
    "같은 봉고 드럼과 빈 칠판에 더 다가감, 칠판 받침에 이슬 맺힌 초록 잎과 금빛 화살표 유리 구슬이 나란히 같은 빛(자연=양자)",
    "깨끗한 유리 실험대, 파랑·흰 구슬 막대 분자 모형과 반투명 푸른 리본 단백질 모형, 둘레에 푸른·금빛 빛 안개",
    "칙칙한 회색 책상의 데스크톱, 화면 속 회색 빛 고리가 겨우 시작됨, 옆에 꺼진 분자 모형, 쌓인 먼지와 마른 낙엽(수년)",
    "남색 공간에 뜬 분자 모형을 푸른·금빛 리본이 구슬마다 정확히 감싸고, 옆 유리 구슬과 함께 민트빛으로 빛남",
    "늦은 밤 바이오 실험실 책상, 산호빛 모니터에 알 수 없는 뒤엉킨 물결 모양, 앞에 현미경과 분자 모형, 뒤로 밀린 빈 의자",
    "밝은 흰 실험실 책상 위 민트빛 흰 분석 상자, 옆 모니터에 글자 없는 색 블록이 흐름도로 쌓임, 앞에 분자 모형",
    "흰·남색 실험실, 분석 상자 위에 뜬 입체 다층 구슬 네트워크, 옆 분자 모형이 민트빛, 거의 찬 빛 고리",
    "햇살 드는 바이오 실험실, 흰 실험대 위 분자 모형 셋 중 가운데만 민트빛(신약 후보), 뒤 모니터에 정점으로 오르는 곡선",
    "같은 금빛 스포트라이트 강의실, 뒤에 봉고 드럼과 빈 칠판, 앞 나무 탁자 위 민트빛 흰 분석 상자",
]
motions_ko = [
    "분필 가루가 빛 속을 떠다니고 빈 칠판 위 빛이 은은히 밝아짐",
    "유리 구슬과 이슬이 함께 밝아지고 금빛 화살표가 살짝 돎",
    "분자 모형이 천천히 돌고 둘레 빛 안개가 은은히 맥박침",
    "회색 고리가 아주 조금만 나아가고 먼지가 떠다님",
    "빛 리본이 분자를 감돌고 둘이 같은 박자로 민트빛",
    "모니터의 뒤엉킨 모양이 산호빛으로 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛",
    "구슬이 층층이 정렬되고 빛 고리가 민트빛으로 가득 참",
    "가운데 분자가 더 밝은 민트빛, 곡선 정점이 빛남",
    "칠판 위 조명이 밝아지고 분석 상자가 한 번 민트빛으로 빛남",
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
