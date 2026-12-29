"""대본 v6 방식 예시 1편: EP.13 에니그마 암호와 양자 파워 (12-21 사용자 "팀원전달_대본v6 방식으로 예시용 숏폼 하나, 다음 대기열 편으로").

- 대사·덩어리: Downloads/팀원전달_대본v6/팀원전달_대본v6/기획틀/CEO_EP13.json 의 subtitle·phrases 그대로(글자 한 자도 안 바꿈).
- 장면: 같은 파일의 visual_hint(대표 연출 메모)를 따르되, 사람·실존 인물·읽히는 글자·로고는 빼고 상징 사물로 바꿈.
  (튜링 → 해독 기계 자체, 연구원·연구팀 → 빈 의자·결과 화면, StatUpAI 로고 → 분석 상자, 끝은 Elixir 카드)
- 자막 방식 문서(팀원전달_자막/자막_방식_정리.md): 주인공은 화면 위쪽 1/3, 자막은 55% 높이에 한 줄씩 따로 입힘.
결과: 키트 output/plans_v6ex/e6v13.json (cutlist_driver·after_run 이 같은 파일을 씀)
"""
import json
import re
from pathlib import Path

SID = "e6v13"
SRC = Path("C:/Users/shj04/Downloads/팀원전달_대본v6/팀원전달_대본v6/기획틀/CEO_EP13.json")
OUT = Path("C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_v6ex") / f"{SID}.json"
src = json.loads(SRC.read_text(encoding="utf-8"))

STYLE = ("Cinematic photorealistic 3D render, realistic settings, deep navy and soft blue lighting with warm gold accents, "
         "crisp detail, shallow depth of field, vertical 9:16 composition, main subject placed in the upper third of the frame, "
         "calm uncluttered space in the middle and lower part, no text, no letters, no logos, no readable writing on any screen.")
END = " No numbers, letters, or labels anywhere."
CIPHER = "a heavy antique cipher machine with a dark metal body, three brass rotor wheels on top and rows of blank round buttons, no letters on it"
BOX = ("a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow "
       "on its lid, no logo or text on it")
LOCK = "The camera remains locked off. Nothing enters the frame. "

scenes = [
    f"A 1940s underground operations room at night with bare brick walls. In the upper third, under a single warm hanging bulb, {CIPHER}, sits close on a worn wooden desk. Deep navy shadows fill the lower part.",
    f"The same underground room, wider. In the upper third, a wall-sized bronze decoding machine fills the back wall, its front covered with rows of large round drums in black, red and brass. Below the drums, a long row of small round lamps glows scattered red.",
    "A dark modern quantum lab. In the upper third floats a large glowing blue circular dial made of thin rings of light, shaped like a brass rotor wheel, with a transparent glass sphere holding a small golden arrow at its center. Around it a vast pattern of tiny blue and gold dots fills the dark.",
    "A dark modern financial security control room at night with empty desks in rows. In the upper third, a huge curved wall screen glows with countless tiny blue dots flowing in smooth streams. Hidden among them, one tiny red dot flickers faintly. Desk monitors below glow dim blue.",
    "Close view of the huge curved wall screen in the dark control room, countless tiny blue dots flowing in smooth streams. A wide band of soft blue scanning light crosses the upper third, and inside it three tiny red dots are clearly lit, each ringed by a bright gold circle.",
    "A dim financial security lab late at night. An empty office chair is pushed back from a cluttered desk under one desk lamp. In the upper third, a wide monitor glows with a dense tangle of scattered colored blocks and crossing lines tinted coral-red. Crumpled paper sheets lie on the desk.",
    f"A bright tidy security lab desk in soft daylight. In the upper third, a wide monitor shows rounded colorful blocks stacking neatly into tidy columns. In front of it stands {BOX}.",
    f"A white and navy studio. In the upper third floats a large 3D grid of hundreds of small glowing blue cubes, and a few cubes deep inside glow red, each wrapped in a thin gold outline. Below the grid stands {BOX}.",
    f"A sunlit modern research office with an empty meeting table. In the upper third, a wall display shows a mint-green curve rising high to a bright peak and a coral curve falling low. On the table stands {BOX}.",
    f"The underground room with brick walls, now lit warm gold. In the upper third, a large shield shape of soft mint-green light rises above the glowing brass rotor wheels of an old cipher machine. In front on the wooden desk stands {BOX}.",
]
motions = [
    "The three brass rotor wheels turn slowly one step at a time and the hanging bulb glows warm and steady, then everything holds still.",
    "The round drums spin and then stop together, and the row of small lamps turns from scattered red to steady warm gold, then everything holds still.",
    "The blue rings of the dial turn quickly in opposite directions and a fine grid of blue light sweeps across the dot pattern in one fast pass, then everything holds still.",
    "The blue dot streams flow steadily across the wall screen and the one tiny red dot flickers faintly, then everything holds still.",
    "The band of blue scanning light moves slowly down the screen and the gold rings around the red dots brighten one by one, then everything holds still.",
    "The coral-red tangle on the monitor flickers softly and the desk lamp light stays steady, then everything holds still.",
    "The colorful blocks on the monitor snap into place one by one and the analysis box glows softly mint-green, then everything holds still.",
    "A soft wave of mint-green light passes through the cube grid and the red cubes in gold outlines brighten, then everything holds still.",
    "The mint-green curve glows brighter at its peak while warm sunlight fills the room, then everything holds still.",
    "The brass rotor wheels turn once and stop, and the mint-green shield of light brightens and settles, then everything holds still.",
]
assert len(scenes) == len(motions) == len(src["cuts"]) == 10

PERSON = re.compile(r"\b(person|people|man|woman|men|women|researcher|scientist|developer|engineer|analyst|team|turing|"
                    r"hand|hands|finger|face|character|figure|silhouette|logo)\b", re.I)
RISK = re.compile(r"\b(candle|fire|flame|rod|tube|beam|mirror|pour|cup|gap|halves|keyboard|keys|typing)\b", re.I)


def width(p):  # 팀원 문서: 한글 1, 영문·숫자 0.6, 띄어쓰기 0.3 (그 밖 문장부호 0.3)
    return sum(1 if "가" <= ch <= "힣" else 0.6 if ch.isalnum() else 0.3 for ch in p)


def norm(s):
    return re.sub(r"[\s/,]", "", s)


cuts, errs, warns = [], [], []
for i, (c, s, m) in enumerate(zip(src["cuts"], scenes, motions), 1):
    scene, motion = s + END, LOCK + m
    if not (250 <= len(scene) <= 450):
        errs.append(f"컷 {i} 장면 길이 {len(scene)}")
    if len(motion) > 260:
        errs.append(f"컷 {i} 움직임 길이 {len(motion)}")
    for t in (scene, motion):
        if PERSON.search(t.replace(BOX, "")):  # 분석 상자 문구의 'no logo' 는 빼고 봄
            errs.append(f"컷 {i} 사람·로고 낱말: {PERSON.findall(t.replace(BOX, ''))}")
        if RISK.search(t):
            warns.append(f"컷 {i} 주의 낱말: {RISK.findall(t)}")
    if norm("".join(c["phrases"])) != norm(c["subtitle"]):
        errs.append(f"컷 {i} phrases 와 subtitle 이 다름")
    for p in c["phrases"]:
        if width(p) > 11:
            errs.append(f"컷 {i} 덩어리 폭 {width(p):.1f} > 11: {p}")
    if "StatUpAI" in c["subtitle"] and BOX not in scene:
        errs.append(f"컷 {i} 상품 컷인데 분석 상자 없음")
    cuts.append({"subtitle": c["subtitle"], "phrases": c["phrases"], "scene": scene, "motion": motion,
                 "visual_hint": c["visual_hint"]})

plan = {"title": "EP.13 " + src["title"], "image_style": STYLE, "cuts": cuts,
        "_source": "팀원전달_대본v6/기획틀/CEO_EP13.json (subtitle·phrases 그대로), 장면은 visual_hint 를 사람·글자 없이 옮김"}
for e in errs:
    print("오류:", e)
for w in warns:
    print("주의:", w)
if errs:
    raise SystemExit(1)
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(json.dumps(plan, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"{SID} 컷 {len(cuts)} | 오류 0 | 주의 {len(warns)} | 장면 길이 {[len(c['scene']) for c in cuts]}")
print("덩어리 폭 최대", max(width(p) for c in cuts for p in c["phrases"]), "→", OUT)
