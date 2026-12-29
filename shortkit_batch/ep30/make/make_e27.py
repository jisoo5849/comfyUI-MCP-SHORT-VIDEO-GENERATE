"""e27 EP.27 단백질 접힘과 분자 도킹 — scene/motion 기획 생성 (영문판 + 한글판)."""
import json
from pathlib import Path

ID = "e27"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
KIT = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[ID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[ID]["image_style"]

END = "No numbers, letters, or labels anywhere."
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
L = "The camera remains locked off. Nothing enters the frame."
H = "then everything holds still."

# recurring props (identical words every time)
PROT = "a twisted translucent blue ribbon model of a protein with a deep keyhole-shaped pocket"
LOCK = "an antique brass padlock"
KEYMOL = "a small golden key-shaped molecule model of glossy spheres"
QB = "a transparent glass sphere with a small golden arrow inside"
STUDIO = "A dark bio studio in soft navy light."
TANGLE = "a slim monitor glows soft coral-red with dense tangled abstract wavy shapes that cannot be read"


def cap(s):
    return s[0].upper() + s[1:]


scenes = [
    f"{STUDIO} In the upper middle floats {PROT}, glowing softly. Below it on a dark polished surface rests {LOCK} with an "
    f"ornate keyhole, catching warm gold light and echoing the shape of the pocket above. {END}",

    f"{STUDIO} In the upper middle floats {PROT}. In front of it on the dark polished surface lie three small golden "
    f"key-shaped molecule models of glossy spheres, each a different shape; only the middle one matches the pocket and "
    f"glows warmer. {END}",

    f"Macro close view in the dark bio studio. {cap(KEYMOL)} sits snugly inside the pocket of {PROT}, fitting perfectly, "
    f"with a soft blue and gold glow where they meet. {END}",

    f"A plain grey desk under dull grey light. In the upper middle stands {PROT}, and {KEYMOL} sits crooked at the rim of "
    f"its pocket, not fitting, with a soft coral-red glow where they touch. Beside them sits a small desktop computer whose "
    f"blank screen glows plain grey. {END}",

    f"Macro shot in a deep navy space. {cap(KEYMOL)} rests fully seated in the pocket of {PROT}. Fine soft threads of blue "
    f"light and a faint cloud of glow link every contact point, all glowing calm mint-green. {cap(QB)} floats beside them. {END}",

    f"A bio lab desk late at night, lit by one small desk lamp. In the upper middle {TANGLE}. In front of it stand a white "
    f"microscope and a small copy of {PROT}, and an empty lab chair is pushed back from the desk. {END}",

    f"A bright tidy white lab desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor glows with wordless "
    f"colored rounded blocks stacking into a neat flowchart. In front rests {KEYMOL}. {END}",

    f"A calm white and navy lab. Above {BOX} floats {PROT}, with {KEYMOL} seated in its pocket, both glowing soft mint-green. {END}",

    f"A bright modern bio lab in daylight. On a white bench in the upper middle stands {PROT}, with {KEYMOL} seated in its "
    f"pocket, glowing mint-green. Behind it a slim monitor glows with one smooth curve rising to a bright peak. {END}",

    f"{STUDIO} In the upper middle stands {BOX}. In front of it rests {LOCK}, with {KEYMOL} resting in its keyhole, "
    f"both glowing warm gold. {END}",
]

motions = [
    f"{L} The protein ribbon glows softly brighter and a warm glint slides across the brass padlock, {H}",
    f"{L} The middle golden key-shaped molecule glows brighter while the other two stay dim, {H}",
    f"{L} The blue and gold glow where the key-shaped molecule meets the pocket pulses softly, {H}",
    f"{L} The coral-red glow at the crooked contact flickers and the grey screen dims slightly, {H}",
    f"{L} The fine threads of blue light shimmer and the mint-green glow brightens gently, {H}",
    f"{L} The tangled shapes on the monitor flicker faintly in coral-red and the desk lamp light dims a little, {H}",
    f"{L} The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, {H}",
    f"{L} The protein model turns very slowly and its mint-green glow brightens together with the analysis box, {H}",
    f"{L} The seated molecule glows brighter mint-green and the peak of the curve on the monitor shines, {H}",
    f"{L} The golden key-shaped molecule in the keyhole glows brighter and the analysis box glows mint-green once, {H}",
]

scenes_ko = [
    "어두운 바이오 스튜디오, 열쇠 구멍 모양 홈이 깊게 팬 반투명 푸른 리본 단백질 모형이 떠 있고, 아래 바닥에 같은 모양 열쇠 구멍의 옛 놋쇠 자물쇠",
    "같은 단백질 모형 앞 바닥에 모양이 다른 금빛 열쇠 모양 분자 모형 셋, 가운데 하나만 홈에 맞고 더 따뜻하게 빛남",
    "스튜디오 접사, 금빛 열쇠 모양 분자가 단백질 홈에 꼭 맞게 들어가 맞닿은 곳이 푸른·금빛으로 빛남(분자 도킹)",
    "칙칙한 회색 책상, 단백질 홈 가장자리에 열쇠 분자가 비뚤게 걸쳐 산호빛, 옆에 화면이 회색으로 빛나는 작은 데스크톱",
    "남색 공간 접사, 홈에 완전히 앉은 열쇠 분자, 맞닿은 곳마다 가는 푸른 빛 실과 옅은 빛 구름이 민트빛, 옆에 유리 구슬",
    "늦은 밤 바이오 실험실 책상, 산호빛 모니터에 알 수 없는 뒤엉킨 물결 모양, 앞에 현미경과 작은 단백질 모형, 뒤로 밀린 빈 의자",
    "밝은 흰 실험실 책상 위 민트빛 흰 분석 상자, 옆 모니터에 글자 없는 색 블록이 흐름도로 쌓임, 앞에 금빛 열쇠 분자",
    "흰·남색 실험실, 분석 상자 위에 열쇠 분자가 홈에 앉은 단백질 모형이 떠서 함께 민트빛",
    "햇살 드는 바이오 실험실, 흰 실험대 위 열쇠 분자가 앉은 단백질 모형이 민트빛, 뒤 모니터에 정점으로 오르는 곡선",
    "어두운 바이오 스튜디오, 민트빛 흰 분석 상자 앞에 금빛 열쇠 분자가 꽂힌 옛 놋쇠 자물쇠가 금빛으로 빛남",
]
motions_ko = [
    "단백질 리본이 은은히 밝아지고 놋쇠 자물쇠에 따뜻한 빛이 스침",
    "가운데 금빛 열쇠 분자만 밝아지고 나머지 둘은 어두움",
    "열쇠 분자와 홈이 맞닿은 곳의 푸른·금빛이 은은히 맥박침",
    "비뚤게 닿은 곳의 산호빛이 깜빡이고 회색 화면이 조금 어두워짐",
    "가는 푸른 빛 실이 일렁이고 민트빛이 부드럽게 밝아짐",
    "모니터의 뒤엉킨 모양이 산호빛으로 깜빡이고 스탠드 빛이 조금 어두워짐",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛",
    "단백질 모형이 아주 천천히 돌고 분석 상자와 함께 민트빛이 밝아짐",
    "앉은 분자가 더 밝은 민트빛, 곡선 정점이 빛남",
    "자물쇠 속 금빛 열쇠 분자가 밝아지고 분석 상자가 한 번 민트빛으로 빛남",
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
