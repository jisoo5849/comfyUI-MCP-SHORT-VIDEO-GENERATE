import json
from pathlib import Path

SID = "e12"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
LOCK = "The camera remains locked off. Nothing enters the frame. "
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
# recurring props (identical words every time)
DEW = "a large clear dewdrop on a green leaf, holding a tiny glowing miniature world of swirling blue and gold light"
WATCH = "an antique brass pocket watch with a plain cream dial and two slender golden pointers"
CHIP = "a square gold-plated quantum processor chip on a dark circuit board"
PC = "a small desktop computer with a blank softly glowing screen"
PHONE = "a smartphone on a small stand, its display holding colorful rounded cards with no writing"

scenes = [
    f"Extreme macro view on a dark navy desk at night. In the upper middle sits {DEW}. Just below it lies {WATCH}, catching warm gold light. Soft blue bokeh glows in the darkness behind.",
    f"A quiet empty cinema at night with rows of dark red velvet seats, every seat empty. In the upper middle the large cinema screen is blank and glows with a soft dreamy swirl of purple, blue and gold light. On a velvet armrest in the foreground rests {WATCH}.",
    f"A dark navy desk lit softly from above. In the upper middle stands {CHIP}, its fine golden traces glowing soft blue, with a transparent glass sphere holding a small golden arrow resting on it. Off to the left lies {WATCH}, its glow faded to plain grey.",
    f"A dark studio desk in two moods. On the left, {PC} sits in plain grey light beside a tangled grey knot of thread. On the right, {CHIP} glows soft blue, and smooth parallel lines of blue and gold light stream neatly away from it.",
    f"A bright white desk by a large window with a morning city skyline. In the upper middle stands {PHONE}. A thin glowing blue thread links it to {CHIP} resting beside it, both lit by fresh morning sunlight.",
    f"An empty startup meeting room at dusk. A long white table with six empty chairs leads toward the upper middle, where a wall display glows dim grey with a dense knot of tangled grey lines. On the table rests {CHIP}, untouched, glowing faint coral-red.",
    f"A bright tidy desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor displays neat colorful rounded blocks stacking into a clean chain of connected shapes, with no writing.",
    f"A white and navy desk scene. Above {BOX} floats a glowing 3D network of six layered spheres linked by thin light threads. To its right a smartphone glows with colorful rounded cards, joined to the box by a thin mint-green thread.",
    f"A sunlit startup office with a window onto a modern city. On a white desk stands {BOX}. Beside it a smartphone and a tablet on small stands display neat colorful rounded cards and one smooth curve rising to a bright peak, with no writing.",
    f"On the left of a dark desk rests {DEW}. A ribbon of blue and gold light flows from it into {BOX}, then on to a smartphone with colorful rounded cards.",
]
motions = [
    "The swirling blue and gold light inside the dewdrop turns slowly and the slender golden pointers of the pocket watch drift backward a little, then everything holds still.",
    "The dreamy swirl of light on the cinema screen slowly fades to a dim plain glow while the empty seats stay still, then everything holds still.",
    "The golden traces on the chip light up soft blue one after another and the golden arrow in the glass sphere turns slowly, then everything holds still.",
    "The blue and gold light lines on the right flow brighter while the grey left side stays dim and quiet, then everything holds still.",
    "Soft morning sunlight brightens across the desk and the thin blue thread shimmers between the phone and the chip, then everything holds still.",
    "The faint coral-red glow on the chip pulses slowly and the tangled grey lines on the wall display flicker dimly, then everything holds still.",
    "The colorful blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    "The layered spheres settle into tidy rows and the mint-green thread to the phone brightens gently, then everything holds still.",
    "The rising curve on the tablet glows brighter at its peak and the cards on the phone shift into a neater order, then everything holds still.",
    "The ribbon of blue and gold light flows gently from the dewdrop into the box, which brightens once in mint-green, then everything holds still.",
]
ko_scenes = [
    "어두운 책상 접사, 초록 잎 위 큰 이슬방울 안에 푸른·금빛 소용돌이 작은 세계, 아래에 숫자 없는 앤티크 황동 회중시계",
    "텅 빈 밤의 영화관, 붉은 벨벳 좌석, 스크린은 글자 없이 보라·파랑·금빛 몽환 소용돌이로 빛남, 팔걸이 위 회중시계",
    "어두운 책상 위 금도금 양자 프로세서 칩, 금빛 회로가 푸르게 빛나고 위에 금빛 화살표 유리구, 왼쪽 회중시계는 잿빛",
    "왼쪽은 회색빛 데스크톱 컴퓨터와 엉킨 회색 실타래, 오른쪽은 푸른 양자 칩에서 파랑·금빛 평행 빛줄기가 매끄럽게 뻗음",
    "아침 도시가 보이는 창가 흰 책상, 받침대 위 스마트폰(색 둥근 카드), 옆 양자 칩과 가는 푸른 실로 연결",
    "해 질 녘 빈 회의실, 긴 흰 탁자와 빈 의자 여섯, 벽 화면엔 엉킨 회색 선, 탁자 위 양자 칩이 희미한 산호빛",
    "밝은 책상 위 민트빛 흰 분석 상자, 옆 모니터에 색 둥근 블록이 사슬처럼 쌓임(글자 없음), 앞에 푸른 양자 칩",
    "분석 상자 위 여섯 구체가 층층이 이어진 빛의 그물, 오른쪽 스마트폰과 민트빛 실로 연결",
    "햇살 드는 사무실, 분석 상자 옆 스마트폰과 태블릿에 색 카드와 정점으로 오르는 매끄러운 곡선",
    "밤의 책상, 왼쪽 이슬방울 세계, 가운데 분석 상자, 오른쪽 스마트폰, 이슬에서 상자를 지나 폰으로 흐르는 빛 리본",
]
ko_motions = [
    "이슬 속 빛이 천천히 돌고 회중시계 바늘이 살짝 거꾸로 감",
    "스크린의 몽환 소용돌이가 천천히 옅어져 흐린 빛만 남음",
    "칩의 금빛 회로가 차례로 푸르게 켜지고 유리구 화살표가 천천히 돎",
    "오른쪽 빛줄기만 더 밝게 흐르고 왼쪽은 흐린 채 멈춤",
    "아침 햇살이 밝아지고 폰과 칩 사이 실이 반짝임",
    "칩의 산호빛이 천천히 맥박치고 벽 화면 선이 흐리게 깜빡임",
    "블록이 하나씩 자리 잡고 분석 상자가 민트빛으로 빛남",
    "구체들이 가지런히 정렬되고 폰으로 가는 민트 실이 밝아짐",
    "태블릿 곡선 정점이 밝아지고 폰 카드가 가지런해짐",
    "이슬의 빛 리본이 상자로 흘러들고 상자가 한 번 민트빛으로 밝아짐",
]
assert len(scenes) == len(motions) == len(ko_scenes) == len(ko_motions) == len(subs["subs"]) == 10
for a in ko_scenes: assert len(a) <= 130, (len(a), a)
for a in ko_motions: assert len(a) <= 80, (len(a), a)
en = {"title": subs["title"], "image_style": style,
      "cuts": [{"subtitle": s, "scene": sc + END, "motion": LOCK + mo} for s, sc, mo in zip(subs["subs"], scenes, motions)]}
ko = {"title": subs["title"], "image_style": style,
      "cuts": [{"subtitle": s, "scene": sc, "motion": mo} for s, sc, mo in zip(subs["subs"], ko_scenes, ko_motions)]}
for d, p in ((en, K / "plans_ep30_en" / f"{SID}.json"), (ko, K / "plans_ep30" / f"{SID}.json")):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for i, c in enumerate(en["cuts"], 1):
    print(i, len(c["scene"]), len(c["motion"]))
