import json
from pathlib import Path

SID = "e16"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
LOCK = "The camera remains locked off. Nothing enters the frame. "
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
# recurring props (identical words every time)
SWITCH = "a plain white light switch mounted on a small wooden block"
GLOBE = "a clear glass globe on a brass stand with faint golden continents and a small golden arrow inside"
BULB = "a vintage glass light bulb on a small base"

scenes = [
    f"A minimal dark navy studio. On a dark polished table, on the left stands {SWITCH}, lit in flat grey light. On the right, in the upper middle, stands {GLOBE}, glowing soft blue and gold. The two stand side by side like rivals.",
    f"Close low view of the same dark polished table. On the left, {SWITCH} sits in flat grey light. On the right, {GLOBE} glows bright, its golden arrow catching the light. A thin line of soft gold light runs across the table between them.",
    f"Macro view on a dark brushed-metal workbench in plain grey light. Two plain white light switches on small wooden blocks stand side by side; the left one is down, the right one is up. Behind each stands {BULB}: the left bulb is dark, the right bulb glows warm orange.",
    f"Close view in a dark navy space of {GLOBE}. Smooth glowing golden trails loop across its glass surface in every direction, marking endless spots where the golden arrow could point, all shimmering blue and gold.",
    f"A clean modern lab desk. In the upper middle stands {GLOBE}. Just three small glowing blue dots float beside it, and from them a smooth mint-green arc of light curves precisely around the globe to one bright target point.",
    f"A dim office desk late at night under one desk lamp. An empty office chair is pushed back. In the upper middle a monitor glows with a dense knot of tangled grey lines tinted soft coral-red. Beside it stands {GLOBE}, its glow dimmed.",
    f"A bright tidy desk in daylight. In the upper middle stands {BOX}. Beside it a slim monitor displays neat colorful rounded blocks arranged in a ring, with no writing.",
    f"A white and navy scene. Above {BOX} floats a glowing 3D network of six layered spheres linked by thin light threads, framed by one thin precise mint-green ring.",
    f"A bright lab at noon. On a white desk stands {BOX}. Beside it {GLOBE} glows mint-green, and a smooth mint-green curve of light arcs up above them to a bright peak.",
    f"In the dark studio, {SWITCH} sits plain grey on the left, while {GLOBE} glows bright gold behind {BOX}.",
]
motions = [
    "The glass globe glows a little brighter in blue and gold while the white switch stays plain and still, then everything holds still.",
    "The thin line of gold light on the table glows brighter and the golden arrow inside the globe glints, then everything holds still.",
    "The right bulb dims and the left bulb lights up warm orange, then they swap back once, then everything holds still.",
    "The golden arrow inside the globe turns slowly to point at a new spot on the surface and the golden trails shimmer, then everything holds still.",
    "The mint-green arc brightens along its path toward the target point and the three blue dots pulse softly, then everything holds still.",
    "The coral-red tint on the monitor pulses slowly and the dimmed globe glints faintly, then everything holds still.",
    "The colorful blocks on the monitor settle into the ring one by one and the analysis box glows softly mint-green, then everything holds still.",
    "The layered spheres settle into tidy rows inside the mint-green ring, which brightens softly, then everything holds still.",
    "The mint-green curve glows brighter at its peak and the glass globe gleams softly, then everything holds still.",
    "The glass globe glows brighter gold and the analysis box brightens in mint-green while the switch stays plain, then everything holds still.",
]
ko_scenes = [
    "어두운 남색 스튜디오 탁자, 왼쪽 나무 받침의 흰 전등 스위치(회색빛), 오른쪽 금빛 대륙·금빛 화살표가 든 황동 받침 유리 지구본",
    "같은 탁자 낮은 클로즈업, 왼쪽 회색빛 스위치, 오른쪽 밝게 빛나는 지구본, 둘 사이를 가르는 가는 금빛 선",
    "회색빛 금속 작업대, 나란한 흰 스위치 둘(왼쪽 내림·오른쪽 올림), 뒤의 전구는 왼쪽 꺼짐·오른쪽 주황빛",
    "남색 공간 속 유리 지구본 클로즈업, 표면 곳곳을 감도는 금빛 궤적, 화살표가 가리킬 수 있는 무수한 점",
    "깔끔한 연구 책상, 지구본 옆 작은 푸른 점 셋에서 민트빛 호가 지구본을 감아 한 목표점에 정확히 닿음",
    "늦은 밤 스탠드 켜진 책상, 빈 의자, 모니터에 산호빛 엉킨 회색 선, 옆 지구본은 빛이 흐림",
    "밝은 책상 위 민트빛 분석 상자, 옆 모니터에 색 둥근 블록이 고리 모양으로 놓임(글자 없음)",
    "분석 상자 위 층층 구체 여섯의 빛 그물, 가는 민트빛 고리가 정밀하게 둘러쌈",
    "한낮의 밝은 연구실, 분석 상자와 민트빛 지구본, 그 위로 정점까지 솟는 민트빛 곡선",
    "어두운 스튜디오, 왼쪽 작은 회색 스위치, 가운데 금빛으로 빛나는 지구본, 그 앞 분석 상자",
]
ko_motions = [
    "지구본이 파랑·금빛으로 조금 더 밝아지고 스위치는 그대로",
    "탁자 위 금빛 선이 밝아지고 지구본 화살표가 반짝임",
    "오른쪽 전구가 꺼지고 왼쪽이 켜졌다가 한 번 다시 바뀜",
    "지구본 속 화살표가 천천히 새 지점을 가리키고 금빛 궤적이 일렁임",
    "민트 호가 목표점 쪽으로 밝아지고 푸른 점 셋이 맥박침",
    "모니터 산호빛이 천천히 맥박치고 흐린 지구본이 희미하게 반짝임",
    "블록이 하나씩 고리에 자리 잡고 분석 상자가 민트빛으로 빛남",
    "구체들이 민트 고리 안에서 가지런해지고 고리가 은은히 밝아짐",
    "민트 곡선 정점이 밝아지고 지구본이 은은히 반짝임",
    "지구본이 금빛으로, 분석 상자가 민트빛으로 밝아짐, 스위치는 그대로",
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
