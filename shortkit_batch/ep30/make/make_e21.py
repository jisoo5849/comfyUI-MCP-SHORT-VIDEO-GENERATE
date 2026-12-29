import json
from pathlib import Path

SID = "e21"
B = Path("D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30")
K = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output")
subs = json.loads((B / "subs.json").read_text(encoding="utf-8"))[SID]
style = json.loads((B / "styles.json").read_text(encoding="utf-8"))[SID]["image_style"]
END = " No numbers, letters, or labels anywhere."
CAM = "The camera remains locked off. Nothing enters the frame. "
WATCH = "an antique brass pocket watch resting closed"
QUBITS = "five transparent glass spheres, each with a small golden arrow inside,"
BOX = "a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it"
PC = "a small desktop computer with a blank softly glowing screen"


def cap(s):
    return s[0].upper() + s[1:]


scenes = [
    f"A long dim corridor of a modern lab at dawn, lined with dark steel racks with small blue status lights. Far away at its end, in the upper middle, a tall golden quantum machine of stacked gold-plated discs glows softly, distant and small. In the foreground on a steel bench rests {WATCH}.",
    f"A dark lab bench in deep navy light. In the upper middle, {QUBITS} stand in a row on small brass stands, glowing blue. Faint coral-red specks of noise flicker around them like static, blurring two of the golden arrows.",
    f"A quiet office at dusk with a wide window onto a fading orange sky. An empty office chair is turned toward the window. On the desk in the upper middle rests {WATCH}, beside a small desktop computer whose screen is switched off and dark.",
    f"A modern data center at night, server racks with blue status lights fading behind. In the upper middle, the same {QUBITS} glow bright steady blue and gold, linked by thin glowing threads of light, with only a few faint coral-red specks left around them.",
    f"A dim office late at night, lit by one desk lamp. An empty office chair is pushed back from the desk. In the upper middle, a slim monitor displays one narrow winding path weaving between many coral-red dots, tangled and hard to follow. {cap(WATCH)} lies on the desk.",
    f"An empty modern meeting room in daylight, chairs neatly tucked around a long table. In the upper middle, a wall monitor displays one low, flat grey curve that barely rises, with no axes or writing. On the table rests {WATCH}, beside a small stack of blank paper.",
    f"A bright white desk in daylight. In the upper middle stands {BOX}. Beside it, a slim monitor displays wordless colored rounded blocks in a neat flowchart. {cap(WATCH)} rests in front of the box.",
    f"On a white desk sits {BOX}. Above it, the {QUBITS} float in a calm arc, linked by thin steady mint-green threads. Beside it sits {PC}.",
    f"A sunlit startup office in early morning light. In the upper middle, a wall monitor displays one smooth curve rising steeply to a bright mint-green peak, with no axes. Below it on the desk sits {BOX}, beside {WATCH}.",
    f"A dark polished surface lit by the first golden light of sunrise through a tall window. In the upper middle sits {BOX}. In front of it rests {WATCH}, glinting gold.",
]
motions = [
    CAM + "The distant golden machine glows softly while the blue status lights along the corridor blink slowly, then everything holds still.",
    CAM + "The coral-red specks of noise flicker around the spheres and the two blurred arrows waver softly, then everything holds still.",
    CAM + "The orange sky outside fades slowly and the brass pocket watch glints once in the last light, then everything holds still.",
    CAM + "The thin threads between the spheres pulse brightly one after another while the faint coral-red specks fade, then everything holds still.",
    CAM + "The coral-red dots on the monitor flicker faintly and the lamp light dims a little, then everything holds still.",
    CAM + "Daylight shifts softly across the table and the flat grey curve on the monitor flickers dimly, then everything holds still.",
    CAM + "The colored blocks on the monitor settle into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    CAM + "The mint-green threads between the spheres glow steadily brighter and the analysis box pulses softly once, then everything holds still.",
    CAM + "The rising curve glows brighter at its peak and the pocket watch glints in the morning sun, then everything holds still.",
    CAM + "The sunrise light grows slowly warmer and the analysis box glows brighter mint-green, then everything holds still.",
]
ko_scenes = [
    "새벽 실험실의 긴 복도, 양옆 푸른 표시등 강철 랙, 복도 끝 멀리 작은 금빛 원판 양자 기계, 앞쪽 작업대에 닫힌 황동 회중시계",
    "남색 빛 실험대 위 금빛 화살표 유리 구슬 다섯이 받침대에 줄지어 푸르게 빛남, 주위 산호빛 잡음 점에 화살표 둘이 흐려짐",
    "해 질 녘 사무실, 주황빛 하늘 창을 향해 돌려진 빈 의자, 책상 위 회중시계와 꺼진 컴퓨터",
    "밤의 데이터센터, 같은 유리 구슬 다섯이 빛 실로 이어져 또렷한 푸른·금빛으로 빛남, 잡음 점은 조금만 남음",
    "스탠드만 켜진 늦은 밤 사무실, 뒤로 밀린 빈 의자, 모니터에 산호빛 점 사이를 누비는 좁고 엉킨 길, 책상 위 회중시계",
    "낮의 빈 회의실, 벽 모니터에 거의 오르지 않는 평평한 회색 곡선(글자 없음), 탁자 위 회중시계와 빈 종이",
    "밝은 흰 책상 위 민트빛 분석 상자, 옆 모니터에 글자 없는 색 블록 흐름도, 앞에 회중시계",
    "흰 책상 위 분석 상자, 위로 유리 구슬 다섯이 민트빛 실로 이어져 잔잔한 호를 그림, 오른쪽 빈 화면 컴퓨터",
    "이른 아침 햇살 드는 사무실, 벽 모니터 곡선이 민트빛 정점으로 상승, 책상 위 분석 상자와 회중시계",
    "해돋이 금빛이 비치는 광택 바닥 위 분석 상자, 앞에 금빛으로 반짝이는 회중시계",
]
ko_motions = [
    "먼 금빛 기계가 은은히 빛나고 복도 표시등이 천천히 깜빡임",
    "산호빛 잡음 점이 구슬 주위에서 깜빡이고 흐린 화살표 둘이 흔들림",
    "창밖 주황빛 하늘이 천천히 저물고 회중시계가 한 번 반짝임",
    "구슬 사이 빛 실이 차례로 밝게 맥박치고 산호빛 점은 사라져 감",
    "모니터의 산호빛 점이 희미하게 깜빡이고 스탠드 빛이 조금 어두워짐",
    "햇빛이 탁자 위로 살짝 옮겨 가고 회색 곡선이 흐리게 깜빡임",
    "색 블록이 하나씩 자리 잡고 분석 상자가 은은히 민트빛으로 빛남",
    "구슬 사이 민트빛 실이 점점 밝아지고 분석 상자가 한 번 맥박침",
    "곡선 정점이 밝아지고 회중시계가 아침 햇살에 반짝임",
    "해돋이 빛이 천천히 따뜻해지고 분석 상자가 더 밝은 민트빛으로 빛남",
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
