import json
from pathlib import Path

SID = "e05"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
DOORS = "five tall arched doorways of soft light in a row, glowing blue, violet, gold, mint-green and coral"
SPHERE = "a transparent glass sphere with a small golden arrow inside"
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
PC = "a small desktop computer with a blank softly glowing screen"

scenes = [
    f"Wide view of an empty dark cinema at night, rows of plush navy seats in the lower part. On the stage in the upper middle stand {DOORS}. Through each doorway a different misty landscape shows: a city at dawn, a forest, a desert, a sea, snowy peaks. The screen behind glows blank pale blue.",
    f"A dark quantum lab desk with blurred blue server racks behind. In the upper middle rests {SPHERE}, glowing softly. Around it, five tiny arched doorways of soft light float in a slow ring, each glowing a different color: blue, violet, gold, mint-green and coral, like small worlds orbiting the sphere.",
    f"A dim plain office desk. On the left sits {PC} in plain grey light. From it a narrow path of grey stepping stones leads to five tall arched doorways in a row. Only the first doorway on the left glows; the other four are dark grey and unlit.",
    f"Close view on the dark lab desk. In the upper middle {SPHERE} glows bright gold. From it a wide fan of fine branching paths of light spreads outward like the limbs of a tree, splitting again and again into many directions, every branch lit at the same moment against a deep navy background.",
    "An empty modern startup meeting room at night with a city skyline beyond the glass wall. On the long wooden table in the upper middle rests a miniature city model. From one small glowing starting point, three paths of light branch across the model toward a tiny shop, a tiny factory and a tiny tower, each path a different soft color.",
    f"A cluttered office desk late at night. In the middle, {PC} now shows a jumble of scattered wordless colored blocks tinted with a soft coral-red glow. Beside it {SPHERE} sits dim and unlit, and a loose tangle of black cables lies across the desk under a single desk lamp.",
    f"A bright tidy desk in soft daylight. In the upper middle stands {BOX}. Beside it a slim monitor shows neat colorful rounded blocks stacking themselves into tidy columns of a clean flowchart, with no readable writing. A small potted plant stands to the right.",
    f"The same bright tidy desk. On the left stands {BOX}. Behind it, a wide fan of fine branching paths of light spreads outward like tree limbs, every branch soft mint-green. Beside it rests {PC}.",
    f"A calm office at dusk. In the middle stands {BOX}, beside a slim monitor with one smooth rising mint-green curve. In the soft background, five tall arched doorways of light; the mint-green one glows brightest.",
    f"The same empty dark cinema at night. On the stage stand five tall arched doorways of light; the middle one glows bright mint-green, the others dimmed. On a small dark pedestal at the stage edge stands {BOX}.",
]
motions = [
    "The camera remains locked off. Nothing enters the frame. The five glowing doorways pulse softly one after another and the misty landscapes inside them drift gently, then everything holds still.",
    "The camera remains locked off. Nothing enters the frame. The five tiny glowing doorways drift slowly around the glass sphere while the golden arrow inside glints softly, then everything holds still.",
    "The camera remains locked off. Nothing enters the frame. The light of the first doorway fades and the second doorway lights up, one at a time, while the others stay dark, then everything holds still.",
    "The camera remains locked off. Nothing enters the frame. All the branching paths of light brighten together at once and shimmer softly, then everything holds still.",
    "The camera remains locked off. Nothing enters the frame. The three light paths on the city model glow brighter one after another, then everything holds still.",
    "The camera remains locked off. Nothing enters the frame. The coral-red glow on the screen flickers softly and the desk lamp light stays steady, then everything holds still.",
    "The camera remains locked off. Nothing enters the frame. The colorful blocks on the monitor snap into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    "The camera remains locked off. Nothing enters the frame. The mint-green branches of light brighten outward from the analysis box and shimmer gently, then everything holds still.",
    "The camera remains locked off. Nothing enters the frame. The mint-green curve on the monitor glows brighter and the mint-green doorway behind pulses softly, then everything holds still.",
    "The camera remains locked off. Nothing enters the frame. The mint-green doorway brightens slowly and the analysis box glows in the same mint-green light, then everything holds still.",
]
ko_scenes = [
    "빈 영화관 무대 위 다섯 빛의 아치문(파랑·보라·금·민트·산호), 문마다 다른 풍경(도시·숲·사막·바다·설산), 스크린은 빈 채로 빛남",
    "양자 실험실 책상 위 금빛 화살표가 든 유리구, 그 둘레를 작은 빛의 문 다섯 개가 고리처럼 돎",
    "회색빛 데스크톱 컴퓨터에서 이어진 회색 징검돌 길 끝의 다섯 문, 맨 왼쪽 문만 켜짐",
    "유리구에서 나뭇가지처럼 갈라져 퍼지는 수많은 빛의 길, 모두 동시에 켜짐",
    "밤의 회의실 탁자 위 축소 도시 모형, 한 점에서 가게·공장·탑으로 갈라지는 빛의 길 셋",
    "어지러운 개발자 책상, 모니터에 흩어진 색 블록과 산호빛, 꺼진 유리구, 엉킨 케이블",
    "밝은 책상 위 민트빛 분석 상자, 모니터의 색 블록이 깔끔한 흐름도로 쌓임",
    "분석 상자 뒤로 민트빛 나뭇가지 빛의 길이 넓게 퍼짐, 옆에 데스크톱 컴퓨터",
    "해 질 녘 사무실, 분석 상자와 민트 상승 곡선 모니터, 뒤에 다섯 문 중 민트 문이 가장 밝음",
    "다시 빈 영화관 무대, 가운데 민트 문만 밝고 나머지는 흐림, 무대 끝 받침대 위 분석 상자",
]
ko_motions = [
    "문들이 차례로 은은히 빛나고 안쪽 풍경이 살짝 흐름",
    "작은 문들이 유리구 둘레를 천천히 돎",
    "첫 문이 꺼지고 둘째 문이 켜짐, 하나씩",
    "모든 빛의 가지가 한꺼번에 밝아짐",
    "빛의 길 셋이 차례로 밝아짐",
    "화면의 산호빛이 가볍게 깜빡임",
    "블록이 하나씩 맞춰지고 상자가 민트빛으로 빛남",
    "민트빛 가지가 상자에서 바깥으로 밝아짐",
    "민트 곡선이 밝아지고 뒤의 민트 문이 은은히 빛남",
    "민트 문이 천천히 밝아지고 상자도 같은 빛",
]
assert len(scenes) == len(motions) == len(ko_scenes) == len(ko_motions) == len(subs["subs"]) == 10
en = {"title": subs["title"], "image_style": style,
      "cuts": [{"subtitle": s, "scene": sc + END, "motion": mo} for s, sc, mo in zip(subs["subs"], scenes, motions)]}
ko = {"title": subs["title"], "image_style": style,
      "cuts": [{"subtitle": s, "scene": sc, "motion": mo} for s, sc, mo in zip(subs["subs"], ko_scenes, ko_motions)]}
for d, p in ((en, K / "plans_ep30_en" / f"{SID}.json"), (ko, K / "plans_ep30" / f"{SID}.json")):
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8")
for i, c in enumerate(en["cuts"], 1):
    print(i, len(c["scene"]), len(c["motion"]))
