import json
from pathlib import Path

SID = "e17"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
LOCK = "The camera remains locked off. Nothing enters the frame. "
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
# recurring props (identical words every time)
LIB = "a grand round library at night, tall dark wooden bookshelves with plain blank spines curving into darkness"
BOOKS = "six plain leather books floating in the air with their blank pages fanned out"
SPHERE = "a transparent glass sphere with a small golden arrow inside"
PC = "a small desktop computer with a blank softly glowing screen"
ROOM = "a large corporate control room with a glass wall over a glowing city skyline"
WALL = "a huge curved wall display"

scenes = [
    f"Inside {LIB}. In the upper middle, {BOOKS}, all glowing warm gold at the same moment. Fine golden dust drifts through the soft light, and a polished reading table stands below.",
    f"Inside {LIB}. In the middle floats {SPHERE}, glowing a mix of blue and gold. Around it, {BOOKS} send soft ribbons of blue light into the sphere, all at the same time.",
    f"A plain grey reading desk at the foot of a dark bookshelf. On the left sits {PC} in plain grey light. In front of it stands one straight row of six plain closed books with blank spines. Only the first book on the left glows faintly; the others wait in grey shadow.",
    f"A dark navy space. In the upper middle a wide fan of six large thin transparent glass pages spreads in a half circle around {SPHERE} at its center. One soft sweep of blue and gold light lights every page at once.",
    f"Night in {ROOM}. In the upper middle {WALL} rushes with dense streams of soft blue and white light flowing downward. Below it stand rows of dark server racks with small blue status lights.",
    f"A cluttered office desk late at night under one desk lamp. Six plain closed books are piled in a tall heavy stack beside a monitor that glows with a dense knot of tangled grey lines tinted soft coral-red. Three empty office chairs are pushed back.",
    f"A bright tidy office desk in daylight. In the upper middle stands {BOX}. Beside it a slim monitor displays six colorful rounded blocks lined up side by side in parallel rows, with no writing. A plain closed book rests in front.",
    f"A data center at night with rows of server racks and small blue status lights. Above {BOX} floats a glowing 3D network of six layered spheres, and soft streams of blue light flow from the racks into it all at once.",
    f"Dawn in {ROOM}. {WALL.capitalize()} glows with one smooth mint-green curve rising steeply to a bright peak. On the desk below stands {BOX}.",
    f"Inside {LIB}. On a reading table stands {BOX}. Above it, {BOOKS}, glowing warm gold.",
]
motions = [
    "All six floating books glow brighter at the same instant and the golden dust drifts slowly, then everything holds still.",
    "The ribbons of blue light from all six books brighten together and the golden arrow in the sphere turns slowly, then everything holds still.",
    "The faint glow on the first book fades and the second book lights up, one at a time, while the others stay grey, then everything holds still.",
    "A single soft wave of blue and gold light sweeps across all six glass pages at once, then everything holds still.",
    "The streams of light on the curved wall display rush downward steadily and the small blue status lights blink, then everything holds still.",
    "The coral-red tint on the tangled lines pulses slowly while the lamp light stays steady, then everything holds still.",
    "All the colorful blocks on the monitor light up at the same moment and the analysis box glows softly mint-green, then everything holds still.",
    "The streams of blue light flow steadily into the network and the layered spheres settle into tidy rows, then everything holds still.",
    "The mint-green curve glows brighter at its peak and soft dawn light spreads across the room, then everything holds still.",
    "All six floating books glow warm gold together and the analysis box brightens in mint-green, then everything holds still.",
]
ko_scenes = [
    "밤의 거대한 원형 도서관(글자 없는 책등), 위쪽에 빈 페이지를 펼친 가죽 책 여섯 권이 떠서 동시에 금빛으로 빛남, 금빛 먼지",
    "같은 도서관, 가운데 파랑·금빛이 섞여 빛나는 금빛 화살표 유리구, 떠 있는 책 여섯 권이 동시에 푸른 빛 리본을 보냄",
    "책장 아래 회색 책상, 왼쪽 회색빛 데스크톱 컴퓨터, 앞에 덮인 책 여섯 권이 일렬, 맨 왼쪽 한 권만 희미하게 빛남",
    "남색 공간, 유리구를 중심으로 반원 부채꼴로 펼쳐진 투명 유리 페이지 여섯 장, 한 번의 빛이 모든 장을 동시에 비춤",
    "밤의 기업 관제실(유리벽 너머 도시), 곡면 대형 벽 화면에 푸른·흰 빛 흐름이 쏟아지듯 흐름, 아래 서버 랙",
    "늦은 밤 어지러운 책상, 높이 쌓인 덮인 책 여섯 권, 옆 모니터에 산호빛 엉킨 회색 선, 빈 의자 셋",
    "밝은 책상 위 민트빛 분석 상자, 옆 모니터에 색 둥근 블록 여섯이 나란히(글자 없음), 앞에 덮인 책 한 권",
    "밤의 데이터센터, 분석 상자 위 층층 구체 여섯의 빛 그물, 서버 랙에서 푸른 빛 흐름이 한꺼번에 흘러듦",
    "새벽의 기업 관제실, 곡면 벽 화면에 가파르게 오르는 민트 곡선, 아래 책상 위 분석 상자",
    "원형 도서관 열람 탁자 위 분석 상자, 그 위로 빈 페이지를 펼친 책 여섯 권이 떠서 함께 금빛으로 빛남",
]
ko_motions = [
    "떠 있는 책 여섯 권이 한순간에 더 밝아지고 금빛 먼지가 천천히 떠다님",
    "여섯 책의 푸른 리본이 함께 밝아지고 유리구 화살표가 천천히 돎",
    "첫 책의 빛이 꺼지고 둘째 책이 켜짐, 한 권씩",
    "부드러운 빛 물결 하나가 여섯 유리 페이지를 한꺼번에 훑음",
    "벽 화면의 빛 흐름이 꾸준히 쏟아지고 서버 표시등이 깜빡임",
    "엉킨 선의 산호빛이 천천히 맥박치고 스탠드 빛은 그대로",
    "모니터 블록이 동시에 켜지고 분석 상자가 민트빛으로 빛남",
    "푸른 빛 흐름이 그물로 흘러들고 구체들이 가지런해짐",
    "민트 곡선 정점이 밝아지고 새벽빛이 방에 번짐",
    "떠 있는 책들이 함께 금빛으로 빛나고 분석 상자가 민트빛으로 밝아짐",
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
