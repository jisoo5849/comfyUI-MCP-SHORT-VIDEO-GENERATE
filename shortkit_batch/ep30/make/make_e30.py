"""e30 EP.30 양자컴퓨팅의 대중화 — scene/motion 기획 생성 (영문판 + 한글판)."""
import json
from pathlib import Path

ID = "e30"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
KIT = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[ID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[ID]["image_style"]

END = "No numbers, letters, or labels anywhere."
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
L = "The camera remains locked off. Nothing enters the frame."
H = "then everything holds still."

# recurring props (identical words every time)
OLDPC = "an old room-sized computer of rows of grey metal cabinets with round dials and large tape reels"
PHONE = "a smartphone with a blank glowing screen"
DESK = "a light wooden desk by a sunny window"
QB = "a transparent glass sphere with a small golden arrow inside"
WALL = "a tall dark glass wall panel filled with faint tangled abstract curving shapes and dots that cannot be read"


def cap(s):
    return s[0].upper() + s[1:]


scenes = [
    f"A vintage computer room in cool plain grey light, like an old photograph. In the upper middle stands {OLDPC}, filling "
    f"the whole room, with small amber indicator lights. An empty swivel chair sits before the cabinets on a polished floor. {END}",

    f"A bright modern apartment in warm daylight. In the upper middle, {PHONE} rests on {DESK}, small and simple, beside a "
    f"green potted plant. Soft sunlight falls across the desk. {END}",

    f"The same {DESK[2:]} in warm daylight. In the upper middle, {QB} rests right beside {PHONE}, both glowing softly blue "
    f"and gold, as ordinary as any other thing on the desk. {END}",

    f"A wide bright modern hall. In the upper middle stands {WALL}, glowing soft coral-red. In front of it, {QB} rests on a "
    f"small white pedestal, unable to pass. {END}",

    f"The same wide bright hall. In the upper middle on a white desk, a slim monitor glows with wordless colored rounded "
    f"blocks stacking into a neat flowchart, beside {QB}. Behind them, a tall glass wall panel is now clear and almost "
    f"invisible. {END}",

    f"A bright tidy white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor glows with wordless "
    f"colored rounded blocks stacking into a neat flowchart. In front rests {PHONE}. {END}",

    f"A calm white and navy room. A glowing 3D network of layered spheres floats above {BOX}, and a ring of light beside it "
    f"is almost full of mint-green light. {END}",

    f"A sunlit startup office. In the upper middle a wall monitor glows with one smooth curve rising steeply to a bright peak. "
    f"Below it on the desk rests a smartphone whose screen glows with neat colored rounded cards, beside a small green "
    f"potted plant. {END}",

    f"A bright modern research lab in daylight. On a white bench in the upper middle stand a white microscope and a glossy "
    f"ball-and-stick molecule model of blue and white spheres glowing mint-green. Behind them a slim monitor glows with two "
    f"smooth curves lying exactly on top of each other. {END}",

    f"Night city lights glow outside. In the dim background stands {OLDPC}. In the upper middle on a desk stands {BOX}, "
    f"beside {PHONE}. {END}",
]

motions = [
    f"{L} The small amber indicator lights blink slowly and the large tape reels turn a little, {H}",
    f"{L} The blank screen of the smartphone glows softly brighter and the plant leaves sway gently, {H}",
    f"{L} The glass sphere and the smartphone screen glow brighter together and the golden arrow turns slightly, {H}",
    f"{L} The coral-red glow of the glass wall pulses slowly and the faint shapes on it flicker, {H}",
    f"{L} The colored blocks on the monitor settle into place one by one and the glass sphere glows brighter, {H}",
    f"{L} The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, {H}",
    f"{L} The layered spheres settle into tidy rows and the ring fills completely with mint-green light, {H}",
    f"{L} The rising curve glows brighter at its peak and the cards on the phone shift into a neater order, {H}",
    f"{L} The molecule model turns slowly and the two curves on the monitor glow brighter mint-green, {H}",
    f"{L} The analysis box glows mint-green once and the smartphone screen brightens softly, while the old cabinets stay dim, {H}",
]

scenes_ko = [
    "옛 사진 같은 회색 빛의 옛 전산실, 둥근 다이얼과 큰 테이프 릴이 달린 회색 금속 캐비닛 줄이 방을 가득 채움, 호박색 표시등, 빈 회전의자",
    "따뜻한 햇살의 현대 아파트, 창가 원목 책상 위 빈 화면이 빛나는 작고 단순한 스마트폰, 옆에 초록 화분",
    "같은 창가 원목 책상, 스마트폰 바로 옆에 금빛 화살표 유리 구슬이 나란히 푸른·금빛, 책상 위 평범한 물건처럼",
    "넓고 밝은 홀, 알 수 없는 모양이 가득한 높은 유리벽이 산호빛, 그 앞 흰 받침 위에 지나가지 못한 유리 구슬",
    "같은 홀, 흰 책상 위 모니터에 글자 없는 색 블록이 흐름도로 쌓이고 옆에 유리 구슬, 뒤 유리벽은 투명해져 거의 안 보임",
    "밝은 흰 책상 위 민트빛 흰 분석 상자, 옆 모니터에 글자 없는 색 블록이 흐름도로 쌓임, 앞에 스마트폰",
    "흰·남색 공간, 분석 상자 위 입체 다층 구슬 네트워크, 옆 빛 고리가 민트빛으로 거의 가득 참",
    "햇살 드는 스타트업 사무실, 벽 모니터에 가파르게 오르는 곡선, 책상 위 색 카드가 정돈된 스마트폰과 작은 화분",
    "햇살 드는 연구실, 흰 실험대 위 현미경과 민트빛 분자 모형, 뒤 모니터에 정확히 포개진 두 곡선",
    "창밖 밤 도시, 어두운 뒤편에 옛 방 크기 컴퓨터의 회색 캐비닛 줄, 앞 책상 위 민트빛 분석 상자와 스마트폰",
]
motions_ko = [
    "호박색 표시등이 천천히 깜빡이고 테이프 릴이 조금 돎",
    "스마트폰 빈 화면이 은은히 밝아지고 화분 잎이 살랑임",
    "유리 구슬과 폰 화면이 함께 밝아지고 금빛 화살표가 살짝 돎",
    "유리벽의 산호빛이 천천히 맥박치고 흐린 모양이 깜빡임",
    "색 블록이 하나씩 자리 잡고 유리 구슬이 밝아짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛",
    "구슬이 층층이 정렬되고 빛 고리가 민트빛으로 가득 참",
    "곡선 정점이 밝아지고 폰 카드가 정돈됨",
    "분자 모형이 천천히 돌고 두 곡선이 더 밝은 민트빛",
    "분석 상자가 한 번 민트빛으로 빛나고 폰 화면이 밝아짐, 옛 캐비닛은 어두운 채",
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
