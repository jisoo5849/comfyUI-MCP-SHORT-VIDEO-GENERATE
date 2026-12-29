# 어린이 양자 숏폼 15편 지침 (k01~k15, 2026-12-17)

이 문서와 `kids15/plan_final.json`(15편 기획·사실표·말 목록)을 먼저 읽는다. 자기 편(kNN) 파일만 쓰고 다른 편 파일은 건드리지 않는다.

## 1. 사용자 요청 (그대로 지킬 것)
- 양자 컴퓨팅 기술의 양자 머신러닝·양자 알고리즘 숏폼 15편(인문학 '슈뢰딩거의 고양이', '맨해튼 길찾기' 포함).
- 완성 길이 40~50초. 마지막 2초는 Elixir 카드(자동으로 붙음, 자막에 쓰지 않음).
- 영상의 3분의 2 길이까지 스토리. 스토리와 StatUpAi 의 개연성(갑자기 다른 소리 금지). StatUpAi 장점 설명. 마케팅 관점.
- 순서: 주제 제시 → 내용 → StatUpAi 장점 → StatUpAi 마케팅 문구 → Elixir 2초.
- 마케팅 문구 꼴(사용자 예): "StatUpAi를 사용하면 양자 알고리즘을 사용자의 컴퓨터에서 다룰 수 있어요", "StatUpAi와 함께 하면 사용자도 양자 박사가 됩니다".
- 역할: 어린아이에게 양자 알고리즘을 이어 StatUpAi 의 장점을 소개·홍보하는 마케터. 8세도 알아듣게, 어려운 말 없이.

## 2. 틀 (한 편 10컷)
| 컷 | 역할 | 자막에 담을 것 |
|---|---|---|
| 1 | 주제 제시 | 아이가 궁금해할 질문 하나(끝 '?') |
| 2~7 | 스토리 | 한 줄 이야기로 이어지는 6컷. 양자 생각을 쉬운 비유로. 컷 7 은 다음 컷(StatUpAi)으로 넘어갈 '필요'를 만든다 |
| 8 | 장점 1 | `StatUpAi` 처음. 컷 2~7 의 이야기·비유를 그대로 이어받아 장점을 말한다(예: "이 보물찾기 방법을 StatUpAi는 …") |
| 9 | 장점 2 | 다른 장점 하나(근거 있는 것) |
| 10 | 마케팅 문구 | `StatUpAi` 를 넣은 기억에 남는 한마디(사용자 예 꼴) |

## 3. 자막 규칙 (점검기가 오류로 잡는 것 포함)
- 해요체. 두 줄, 가운데 ` / ` 하나. 한 줄 폭 640px 이하(약 13~14자).
- 컷마다 대사(공백 뺀 글자, StatUpAi 는 '스탯업에이아이' 7자로 셈) 12~27자.
- **길이**: 컷 길이 = 대사 글자×0.18초+0.5초를 0.25초 단위로 올림. 10컷 합 어림 **40.5~44.25초**(목표 43초 안팎).
- **스토리 2/3**: 컷 1~7 합 어림 ≥ (컷 합+2.625)×2/3+0.5초. 짧은 문장만 쓰면 모자란다 → **컷 1~7 은 한 컷 20~25자로 넉넉히**, 컷 8~10 은 16~22자로 짧게. (예: 컷 1~7 각 4.5초 = 31.5초, 컷 8~10 합 12초 → 합 43.5초, 기준 31.25초)
- `StatUpAi` 는 이 표기 그대로. 컷 8 에서 처음, 컷 10 에 꼭, 컷 1~7 에는 없음, 모두 3번 이하. 'StatUP AI'·'스탯업' 표기 금지(목소리는 키트가 '스탯업에이아이'로 읽음).
- 금지(키트): 빠르·빠른·빨리·빠름·빠릅·빨라·빨랐·속도·순식간·단숨에·눈 깜짝할 사이·초고속·즉시·시간 단축. 장점은 정확도·결과 품질·쉬움이지 속도가 아니다.
- 8세 눈높이: `kids15/vocab.json` 의 banned_words 는 자막에 쓰지 않는다(점검기 오류). 대신 쉬운 말로.
- 숫자(0~9)·영문(StatUpAi·AI 말고) 금지 → 한글로('천 개', '두 길').
- 양자 오해 금지: 모든 답을 동시에 계산, 모든 길을 한꺼번에 가 봄, 얽힘으로 신호를 보냄, 뇌·마음이 양자 컴퓨터, 양자면 늘 더 정확, 잡음에 강함.
- 제품 주장은 `plan_final.json` 의 fact_sheet 에서 ok_to_use=true 인 것만, 방향만(수치·보장·'100%'·'틀리지 않아요' 금지). 어린이에게 사 달라고 조르게 하는 말 금지.
- 무서운 소재(죽음·독·다침) 금지. 슈뢰딩거 편도 '열어 보기 전에는 모른다' 중심.

## 4. 자막 파일
- `D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/kids15/subs/kNN.json` (UTF-8, BOM 없음, Write 도구로):
  `{"title": "…", "subs": ["…10개…"], "box_cuts": [8, 9, 10]}`
- 제목: 짧고 쉬운 한국어(파일 이름이 됨), 숫자 없이.
- 점검: `"/c/Users/shj04/miniconda3/envs/sec_env/python.exe" -X utf8 "D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/kids15/check_k.py" --subs kNN` → **오류 0**. (주의는 이유가 있으면 둔다.)

## 5. 장면(그림·움직임) 규칙
- 그림: Qwen-Image 원래 판(50스텝·CFG 4, 사용자 12-17 "경량판 사용하지마" — 키트 부정 프롬프트가 먹지만 그래도 장면 글로 막는다). 영상: Wan 2.2 I2V 4스텝, 컷마다 약 4~5초, 카메라 고정.
- image_style 은 키트 기본 그대로(아래 7장 글 그대로). 장면 글에 화풍 말은 쓰지 않는다.
- **한 컷 = 그 컷 자막의 뜻을 사물·도식으로 그대로.** 자막 없이 봐도 이야기가 보이게. 한 편에 그래프·도식(높이가 다른 막대, 갈림길 지도 모양의 길 판, 구슬 무리, 과녁, 저울 등 — 글자·숫자 없이) 3컷 이상.
- **이어 보이게**: 스토리의 대표 사물·색이 컷 1~10 내내 이어진다. 컷 8~10 에는 그 사물과 StatUpAi 상자가 함께 나온다(빛 리본·금실로 이어진 모습 — 들어가는 '움직임' 말고 처음부터 이어져 있는 모습).
- **StatUpAi 상자**: 컷 8·9·10 에만, 이 영문 그대로: `a rounded white clay analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it` (한글: 민트빛이 은은한 둥근 하얀 분석 상자, 뚜껑 위에 금빛 화살표가 든 투명 유리 구슬, 글자·로고 없음). 컷 1~7 에는 'analysis box' 를 쓰지 않는다.
- 색: 맞는 쪽·좋은 결과 = 민트·초록, 틀린 쪽 = 산호, 보통 컴퓨터·예전 방식 = 회색. 컷 9 나 10 중 한 곳에 회색 대 민트 비교(막대 높이·과녁 등)가 있으면 좋다.
- 사람·몸(손·손가락·얼굴) 없음. 동물은 이야기에 꼭 필요할 때만 한 마리(슈뢰딩거 편 고양이: 귀엽게, 잠든·깬 모습, 무서운 것 없음).
- 글자가 찍히기 쉬운 것 금지: 책·종이·간판·화면·지도·시계·계산기·키보드·달력·말풍선·악보·카드·라벨·포스터·동전 무늬·주사위 눈.
- 소품 4개 이하, 배경 단순, 주인공 사물은 크게 가운데 위쪽.
- **손이 나오지 않게(12-17 교훈)**: 핀셋·붓·스포이트·잎·작은 도구처럼 '누가 집어 놓을 것 같은' 작은 소품을 두지 않는다. 쟁반 위 자잘한 구슬 정리, 덜 끝난 공예품처럼 보이는 장면도 피한다. 큰 사물이 이미 다 놓여 있는 완성된 장면으로.
- **움직임(motion)**: 이미 있는 것이 빛나기·밝아지기·어두워지기·반짝이기·제자리에서 천천히 돌기·살짝 흔들리기·잔물결 하나. 금지: 자라기·솟기·쌓이기·옮기기·놓기·붓기·열리기·날아가기·들어오기·나타나기·연기·김. 영문은 반드시 `The camera remains locked off and nothing enters the frame.` 로 시작하고 `…, then everything holds still.` 로 끝낸다. 한글은 `카메라 고정, 화면 밖에서 아무것도 들어오지 않음.` 으로 시작.

## 6. 기획 파일 (키트 형식, Write 도구로, UTF-8 BOM 없음)
- 한글: `C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_k15/kNN.json`
- 영문: `C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_k15_en/kNN.json` (생성에 실제로 쓰임)
- 형식 `{"title", "image_style", "cuts": [{"subtitle", "scene", "motion"}]}` — 다른 칸 없음. title·subtitle 은 자막 파일과 글자 하나 다르지 않게.
- 영문 scene: 2~4문장 250~450자, 구도(위·가운데·왼쪽·오른쪽)·크기·색·클레이 재질을 구체적으로, 끝 문장 `No numbers, letters, or labels anywhere.` 영문 motion 260자 이하. 사람 낱말(person, people, hand, finger, face, scientist, figure, figurine, statue, doll, child, boy, girl, man, woman) 금지.
- 한글 scene 130자·motion 80자 이하. 한글에 '사람·아이·박사·모델' 같은 사람 낱말을 쓰지 않는다('모델'은 '작은 클레이 조형'으로).
- 점검: `"/c/Users/shj04/miniconda3/envs/sec_env/python.exe" -X utf8 "D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/kids15/check_k.py" kNN` → 오류 0.
- 끝나면 `D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/__pycache__`, `kids15/__pycache__` 가 생겼으면 지운다.

## 7. image_style (두 파일 모두 이 글 그대로)
`3D miniature diorama, soft matte clay-like material, macro tilt-shift photography, soft warm studio lighting, shallow depth of field, gentle pastel colors, clean simple background, vertical 9:16 composition, main subject in the upper middle of the frame, no text, no letters, no logos, no people.`

## 8. 참고 (문장 꼴)
- 영문 기획 예: `C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_user3_en/u10.json` (움직임 첫 문장은 이번 규칙대로 바꿔 쓴다).
- 셸 함정: Bash heredoc 은 백슬래시를 줄인다 → 파일은 Write 도구로. 경로는 슬래시(/). 콘솔은 cp949 → 파이썬은 `-X utf8`.
