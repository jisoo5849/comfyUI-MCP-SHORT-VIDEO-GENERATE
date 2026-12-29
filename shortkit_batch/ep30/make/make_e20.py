import json
from pathlib import Path

SID = "e20"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
CAM = "The camera remains locked off. Nothing enters the frame. "
CHAND = "golden chandelier-shaped quantum machine of stacked round gold-plated discs and thin coiled copper wires"
CLOUD = "soft rounded cloud of white light"
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
PC = "a small desktop computer with a blank softly glowing screen"

scenes = [
    f"A clean, dim quantum lab with steel walls in deep navy light. In the upper middle hangs a {CHAND}, suspended from a sturdy steel frame, its gold tiers glinting warmly like a grand chandelier. Small blue status lights glow on dark equipment racks in the background.",
    f"Close view of the lowest tier of the same {CHAND}. Its gold-plated discs are dusted with fine white frost and lit in icy blue, and at the very bottom sits one small square dark chip, glowing faintly blue. Tiny frost crystals sparkle around it in the deep cold.",
    f"Wide view of the frosty lab. In the upper middle, the {CHAND} glows icy blue in front of a tall window onto a deep starry night sky. Heavy steel equipment racks with blue status lights stand below it, and four tall stacks of gold coins rest on the steel floor in front.",
    f"A small company office at night. An empty desk with {PC} sits in the foreground. In the upper middle, beyond a glass wall, a heavy steel lab door stays shut under a soft coral-red light, and through its small round window the {CHAND} glows faintly far away.",
    f"A bright modern office desk in daylight. In the upper middle floats a {CLOUD}. A thin shimmering thread of light runs down from the cloud into a slim monitor on the desk, whose screen displays a small simple golden chandelier shape on a blank blue background.",
    f"The same bright office at dusk. In the upper middle, a slim monitor displays a tall wall of tangled, knotted wavy lines glowing soft coral-red, impossible to read. The {CLOUD} floats dimly above it, and an empty office chair is pushed back from the desk.",
    f"A bright white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor displays wordless colored rounded blocks in a neat flowchart. Above both floats the {CLOUD}, linked to the box by a thin thread.",
    f"On a white desk sits {BOX}. Above it floats the {CLOUD}, holding a glowing network of small glass spheres joined by thin threads of light. A thin shimmering thread links the cloud down to the box.",
    f"A sunlit startup office. In the upper middle, a wall monitor displays one smooth curve rising steeply to a bright mint-green peak, with no axes or writing. Below it on the tidy desk sits {BOX}, beside a smartphone displaying neat colorful rounded cards.",
    f"A dark polished surface in deep navy light. In the upper middle sits {BOX}. Far behind it, in soft focus, the {CHAND} glimmers faintly gold, distant and small.",
]
motions = [
    CAM + "Warm golden glints travel slowly down the tiers of the machine and the blue status lights blink softly, then everything holds still.",
    CAM + "The fine frost sparkles softly and the small chip at the bottom glows with a faint pulse of icy blue, then everything holds still.",
    CAM + "The stars beyond the window twinkle faintly and the gold coin stacks glint in the cold blue light, then everything holds still.",
    CAM + "The coral-red light above the steel door pulses slowly while the distant golden machine glimmers faintly, then everything holds still.",
    CAM + "The thin thread of light shimmers from the cloud down to the monitor and the small golden shape on the screen glows softly, then everything holds still.",
    CAM + "The tangled coral-red lines on the monitor flicker faintly and the white cloud of light dims a little, then everything holds still.",
    CAM + "The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    CAM + "The glass spheres inside the cloud glow brighter one after another and the thread to the box shimmers, then everything holds still.",
    CAM + "The rising curve glows brighter at its peak and the cards on the phone shift into a neater order, then everything holds still.",
    CAM + "The analysis box glows brighter mint-green while the distant golden machine behind it dims softly, then everything holds still.",
]
ko_scenes = [
    "남색 빛의 깨끗한 양자 실험실, 강철 틀에 매달린 금빛 원판 층과 구리선으로 된 샹들리에 모양 양자 기계, 뒤로 푸른 표시등 장비",
    "같은 기계의 가장 아래층 클로즈업, 금빛 원판에 흰 서리가 덮여 얼음빛, 맨 아래 작은 칩이 푸르게 빛나고 서리 결정이 반짝임",
    "서리 낀 실험실 전경, 별이 가득한 창 앞에 얼음빛 샹들리에 기계, 아래 강철 장비 랙, 바닥에 높이 쌓인 금화 더미 넷",
    "밤의 작은 회사 사무실, 앞쪽 빈 책상과 컴퓨터, 유리벽 너머 산호빛 등 아래 닫힌 강철 실험실 문, 둥근 창 너머 멀리 금빛 기계",
    "밝은 낮 사무실 책상, 위에 하얀 빛구름이 떠 있고 가는 빛 실이 모니터로 이어짐, 화면엔 작은 금빛 샹들리에 모양",
    "해 질 녘 같은 사무실, 모니터에 벽처럼 엉킨 산호빛 곡선, 위의 하얀 빛구름은 희미, 뒤로 밀린 빈 의자",
    "밝은 흰 책상 위 민트빛 분석 상자, 옆 모니터에 글자 없는 색 블록 흐름도, 위에 하얀 빛구름이 빛 실로 상자와 이어짐",
    "흰 책상 위 분석 상자, 위에 뜬 하얀 빛구름 속 유리 구슬 그물이 빛나고 빛 실이 상자로 이어짐",
    "햇살 드는 사무실, 벽 모니터 곡선이 민트빛 정점으로 상승, 책상 위 분석 상자와 색 카드 스마트폰",
    "남색 빛 광택 바닥 위 분석 상자, 멀리 뒤로 흐릿하고 작은 금빛 샹들리에 기계",
]
ko_motions = [
    "금빛 반짝임이 기계 층을 따라 천천히 내려가고 표시등이 깜빡임",
    "서리가 반짝이고 맨 아래 칩이 얼음빛으로 은은히 맥박침",
    "창밖 별이 깜빡이고 금화 더미가 푸른빛에 반짝임",
    "문 위 산호빛 등이 천천히 맥박치고 먼 금빛 기계가 희미하게 반짝임",
    "빛 실이 구름에서 모니터로 반짝이고 화면의 금빛 모양이 은은히 빛남",
    "엉킨 산호빛 곡선이 희미하게 깜빡이고 빛구름이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛으로 빛남",
    "구름 속 유리 구슬이 차례로 밝아지고 상자로 가는 실이 반짝임",
    "곡선 정점이 밝아지고 폰 카드가 정돈됨",
    "분석 상자가 더 밝은 민트빛으로 빛나고 뒤의 금빛 기계는 옅어짐",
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
