"""e06 EP.06 양자 도약 (Quantum Jump) — scene/motion 기획 생성 (영문판 + 한글판)."""
import json
from pathlib import Path

ID = "e06"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
KIT = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[ID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[ID]["image_style"]

END = "No numbers, letters, or labels anywhere."
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
L = "The camera remains locked off. Nothing enters the frame."
H = "then everything holds still."

# recurring props (identical words every time)
STAIRS = "a minimalist white staircase"
ORB = "a small glowing blue glass orb"
RINGS = "three thin concentric rings of soft light"
QB = "a transparent glass sphere with a small golden arrow inside"
DRIVES = "a tall stack of six plain grey hard drives"
WALL = "a tall dark glass wall panel filled with faint tangled abstract curving shapes and dots that cannot be read"
NIGHT = "An office desk late at night, lit by one small desk lamp."
TANGLE = "a slim monitor glows soft coral-red with dense tangled abstract wavy shapes that cannot be read"


def cap(s):
    return s[0].upper() + s[1:]


scenes = [
    f"A calm white space in soft navy and blue light. In the upper middle rises {STAIRS}. {cap(ORB)} rests on the top step, "
    f"while only a faint fading blue afterglow remains on the bottom step. The middle steps between them stay clean and "
    f"untouched. {END}",

    f"A deep navy space. In the upper middle glow {RINGS} around a soft bright core, like orbits. A small golden particle "
    f"shines on the outermost ring, and a faint fading golden afterglow remains on the innermost ring, with nothing on the "
    f"ring between them. {END}",

    f"A plain grey server room under dull grey light. In the upper middle a slim monitor glows plain grey with one smooth "
    f"curve that rises and then flattens into a level line. Beside it stands {DRIVES} with small dull status lights, yet "
    f"the line on the screen stays flat. {END}",

    f"{cap(STAIRS)} rises above a flat plain grey landing in soft navy light. In the upper middle, {QB} rests on the top "
    f"step, glowing blue and gold, high above the dim flat grey landing below. A soft arc of blue and gold light curves "
    f"from the landing up to the top step. {END}",

    f"{NIGHT} In the upper middle {TANGLE}. Beside it stands a tall stack of plain unmarked notebooks, and an empty office "
    f"chair is pushed back from the desk. {END}",

    f"{cap(STAIRS)} in dim navy light. Standing across its lowest steps is {WALL}, glowing soft coral-red. {cap(ORB)} rests "
    f"on the floor in front of the wall, unable to climb. {END}",

    f"A bright tidy white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor glows with wordless "
    f"colored rounded blocks stacking into a neat flowchart. In front rests {ORB}. {END}",

    f"A calm white and navy room. A glowing 3D network of layered spheres floats above {BOX}. Behind them rises "
    f"{STAIRS}, with {ORB} shining on its top step. {END}",

    f"A bright modern research office in daylight. In the upper middle a slim monitor glows with one smooth line that runs "
    f"level in plain grey, then steps up to a higher level and continues in bright mint-green. Below it on the white desk "
    f"stands {BOX}. {END}",

    f"{cap(STAIRS)} rises in soft navy and gold light, with {ORB} shining on its top step. In front, on a white desk in the "
    f"upper middle, stands {BOX}, beside a small desktop computer with a blank softly glowing screen. {END}",
]

motions = [
    f"{L} The blue orb on the top step glows brighter while the faint afterglow on the bottom step fades away, {H}",
    f"{L} The golden particle on the outer ring flares brightly and a soft ring of light spreads from it, while the inner afterglow fades, {H}",
    f"{L} The flat line on the grey monitor flickers faintly and the dull status lights blink slowly, {H}",
    f"{L} The glass sphere on the top step glows brighter blue and gold and the arc of light shimmers softly, {H}",
    f"{L} The tangled shapes on the monitor flicker faintly in coral-red and the desk lamp light dims a little, {H}",
    f"{L} The coral-red glow of the glass wall pulses slowly and the faint shapes on it flicker, {H}",
    f"{L} The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, {H}",
    f"{L} The layered spheres settle into tidy rows and the blue orb on the top step glows brighter, {H}",
    f"{L} The mint-green part of the line glows brighter and the analysis box glows softly, {H}",
    f"{L} The blue orb on the top step glows brighter and the analysis box glows mint-green once, {H}",
]

scenes_ko = [
    "남색·푸른 빛의 흰 공간, 미니멀한 흰 계단 꼭대기에 빛나는 푸른 유리 구슬, 맨 아래 계단엔 흐려지는 잔광만, 중간 계단은 깨끗함(순간이동)",
    "남색 공간, 빛나는 중심을 도는 동심원 빛 고리 셋, 바깥 고리에 금빛 입자, 안쪽 고리엔 흐린 잔광, 가운데 고리엔 아무것도 없음",
    "칙칙한 회색 서버실, 모니터의 회색 곡선이 오르다 평평해짐, 옆에 회색 하드디스크 6개 더미, 그래도 선은 평평",
    "흰 계단이 평평한 회색 층계참 위로 솟고, 꼭대기 계단에 푸른·금빛 유리 구슬, 층계참에서 꼭대기로 휘는 빛의 호",
    "늦은 밤 사무실 책상, 산호빛 모니터에 알 수 없는 뒤엉킨 물결 모양, 옆에 표지 없는 공책 더미, 뒤로 밀린 빈 의자",
    "어두운 흰 계단 아래칸을 알 수 없는 모양이 가득한 산호빛 유리벽이 가로막고, 그 앞 바닥에 오르지 못한 푸른 구슬",
    "밝은 흰 책상 위 민트빛 흰 분석 상자, 옆 모니터에 글자 없는 색 블록이 흐름도로 쌓임, 앞에 푸른 유리 구슬",
    "흰·남색 공간, 분석 상자 위 입체 다층 구슬 네트워크, 뒤로 꼭대기에 푸른 구슬이 빛나는 흰 계단",
    "햇살 드는 연구 사무실, 모니터의 회색 평평한 선이 한 단 위로 뛰어올라 민트빛으로 이어짐, 아래 흰 책상에 분석 상자",
    "남색·금빛 속 꼭대기에 푸른 구슬이 빛나는 흰 계단, 앞 흰 책상 위 민트빛 분석 상자와 빈 화면이 은은한 데스크톱",
]
motions_ko = [
    "꼭대기 푸른 구슬이 밝아지고 아래 계단의 잔광이 사라짐",
    "바깥 고리 금빛 입자가 번쩍이며 빛 고리를 퍼뜨리고 안쪽 잔광은 사라짐",
    "회색 모니터의 평평한 선이 흐리게 깜빡이고 상태등이 천천히 깜빡임",
    "꼭대기 유리 구슬이 더 밝아지고 빛의 호가 은은히 일렁임",
    "모니터의 뒤엉킨 모양이 산호빛으로 깜빡이고 스탠드 빛이 조금 어두워짐",
    "유리벽의 산호빛이 천천히 맥박치고 흐린 모양이 깜빡임",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛",
    "구슬 네트워크가 층층이 정렬되고 꼭대기 푸른 구슬이 밝아짐",
    "선의 민트빛 부분이 밝아지고 분석 상자가 은은히 빛남",
    "꼭대기 푸른 구슬이 밝아지고 분석 상자가 한 번 민트빛으로 빛남",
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
