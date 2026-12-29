import json
from pathlib import Path

SID = "e22"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
LOCK = "The camera remains locked off. Nothing enters the frame. "
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
# recurring props (identical words every time)
PC = "a small desktop computer with a blank softly glowing screen"
CORE = "a gleaming golden quantum computer core shaped like a tiered chandelier"
RACKS = "rows of dark server racks with small blue status lights"
ENGINE = "a polished silver car engine with a compact round turbocharger on its side glowing soft blue"

scenes = [
    f"A clean office at night. In the lower left sits {PC}, small and plain, its grey glow fading faintly. Behind it in the upper middle hangs {CORE}, glowing bright blue and gold, towering over the little computer.",
    f"The same office in warmer light. On the left, {PC} glows warm gold again. On the right hangs {CORE}, glowing soft blue. A thin glowing thread of gold and blue light joins the two, shimmering between them.",
    f"A clean garage workshop at night with dark tiled walls. On a steel workbench in the upper middle sits {ENGINE}, its gold edges catching the light. The engine stands alone on the bench, ready and powerful.",
    f"A modern data center. On the left stand {RACKS}. On the right hangs {CORE}. In the middle a stream of soft white light branches in two: a wide white stream flows left into the racks, and one bright blue and gold stream flows right into the quantum core.",
    f"A tidy corporate server room. The {RACKS} stand intact in neat lines, unchanged. Slotted neatly into one rack in the upper middle is a compact gold-plated quantum module glowing soft blue, fitting in as if it always belonged.",
    f"A dark lab. On the left sits {PC}; on the right hangs {CORE}. Between them stands a tall frosted glass wall glowing soft coral-red. A thin glowing thread from the computer stops dim at the wall and never reaches the core.",
    f"A bright desk in daylight. In the upper middle stands {BOX}. On its left sits {PC}, joined to the box by a thin glowing thread. Behind, a slim monitor displays colorful rounded blocks linked in a chain.",
    f"A data center at night with {RACKS} behind. On a white table stands {BOX}. A ribbon of blue light flows from the racks into it, and above it floats a glowing 3D network of six layered spheres.",
    f"The tidy corporate server room in morning light, the {RACKS} unchanged. On a white desk in front stands {BOX}, beside a slim monitor that glows with one smooth mint-green curve rising to a bright peak.",
    f"The clean garage workshop at night. On the steel workbench sits {ENGINE}. Beside it stands {BOX}, joined to the turbocharger by a thin glowing mint-green thread.",
]
motions = [
    "The grey glow of the small desktop computer dims slowly while the golden quantum core glows brighter, then everything holds still.",
    "The thin glowing thread between the computer and the quantum core brightens slowly from end to end, then everything holds still.",
    "Soft blue light pulses slowly inside the round turbocharger and the polished engine gleams, then everything holds still.",
    "The white stream flows steadily into the server racks and the blue and gold stream flows into the quantum core, then everything holds still.",
    "The small blue status lights blink calmly across the racks and the quantum module glows a little brighter, then everything holds still.",
    "The frosted glass wall glows coral-red in slow pulses and the stopped thread flickers dimly, then everything holds still.",
    "The colorful blocks on the monitor link into place one by one and the thin thread to the computer brightens, then everything holds still.",
    "The ribbon of light flows steadily from the racks into the box and the layered spheres settle into tidy rows, then everything holds still.",
    "The mint-green curve glows brighter at its peak and the status lights blink calmly, then everything holds still.",
    "The turbocharger glows brighter blue and the mint-green thread to the analysis box shimmers, then everything holds still.",
]
ko_scenes = [
    "밤의 사무실, 왼쪽 아래 작고 평범한 데스크톱 컴퓨터는 회색빛이 희미해지고, 뒤 위쪽엔 샹들리에 모양 금빛 양자컴퓨터 코어가 크게 빛남",
    "같은 사무실 따뜻한 빛, 왼쪽 컴퓨터가 다시 금빛, 오른쪽 양자 코어는 푸른빛, 둘 사이를 금·파랑 빛 실이 이음",
    "밤의 깔끔한 정비실, 강철 작업대 위 은빛 자동차 엔진과 옆에 푸르게 빛나는 둥근 터보차저",
    "데이터센터, 왼쪽 서버 랙, 오른쪽 양자 코어, 가운데 흰 빛 흐름이 둘로 갈라져 넓은 흰 흐름은 서버로, 밝은 파랑·금 흐름은 코어로",
    "정돈된 기업 서버실, 서버 랙은 그대로, 한 랙에 금도금 양자 모듈이 원래 있던 듯 꼭 맞게 꽂혀 푸르게 빛남",
    "어두운 연구실, 왼쪽 컴퓨터와 오른쪽 양자 코어 사이 산호빛 반투명 유리벽, 컴퓨터에서 나온 실이 벽에 막혀 흐림",
    "밝은 책상 위 민트빛 분석 상자, 왼쪽 컴퓨터와 빛 실로 연결, 뒤 모니터에 색 둥근 블록이 사슬로 이어짐",
    "밤의 데이터센터, 서버 랙에서 푸른 빛 리본이 흰 탁자 위 분석 상자로 흘러듦, 상자 위 층층 구체 여섯의 그물",
    "아침 빛의 기업 서버실, 서버 랙은 그대로, 앞 책상 위 분석 상자와 정점으로 오르는 민트 곡선 모니터",
    "밤의 정비실 작업대 위 은빛 엔진과 푸른 터보차저, 옆 분석 상자와 민트빛 실로 연결",
]
ko_motions = [
    "작은 컴퓨터의 회색빛이 천천히 흐려지고 양자 코어가 더 밝아짐",
    "컴퓨터와 양자 코어 사이 빛 실이 끝에서 끝까지 천천히 밝아짐",
    "터보차저 안 푸른빛이 천천히 맥박치고 엔진이 반짝임",
    "흰 흐름은 서버 랙으로, 파랑·금 흐름은 양자 코어로 꾸준히 흐름",
    "서버 표시등이 차분히 깜빡이고 양자 모듈이 조금 더 밝아짐",
    "유리벽이 산호빛으로 천천히 맥박치고 막힌 실이 흐리게 깜빡임",
    "모니터 블록이 하나씩 이어지고 컴퓨터로 가는 실이 밝아짐",
    "빛 리본이 랙에서 상자로 흐르고 구체들이 가지런해짐",
    "민트 곡선 정점이 밝아지고 서버 표시등이 차분히 깜빡임",
    "터보차저가 더 푸르게 빛나고 분석 상자로 가는 민트 실이 반짝임",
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
