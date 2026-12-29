# -*- coding: utf-8 -*-
"""Replace humanities shorts 56, 59, 62, 63 with four quantum-cognition (양자 인지) shorts. Backup: specs3_pre_qc.py"""
import re, shutil
shutil.copy2("specs3.py", "specs3_pre_qc.py")
s = open("specs3.py", encoding="utf-8").read()

NEW = {
56: '''(56, "질문의_순서", 8,
 [E("옛 서재 탁자에 마주 앉아 묻고 답하는 두 사람, 탁자 위 봉인된 편지 두 통",
    "two people sitting face to face at an old wooden table in a quiet study, one asking and one answering, with two sealed letters lying on the table between them",
    "the candle light on the table flickers softly."),
  E("같은 두 장의 카드를 서로 반대 순서로 놓은 두 줄(둥근 봉인 카드, 네모 봉인 카드)",
    "two rows of cards on a table, each row holding the same two cards, a card with a round wax seal and a card with a square wax seal, laid in opposite order in the two rows",
    "the wax seals glint softly."),
  B("한 점에서 출발해 순서를 바꿔 꺾인 두 길이 서로 다른 두 점에 닿음(비가환)",
    "two paths starting from the same glowing point, one path bending left and then right, the other bending right and then left, ending at two different glowing points far apart",
    "light travels along both paths and the two end points glow."),
  B("체크 표시가 달린 막대그래프와 옆의 톱니바퀴(검정 자동 선택)",
    "a simple bar chart of four bars with a large check mark above it and a small gear beside it",
    "the gear glows softly and the bars light up one after another."),
  B("흔들림 없이 수평을 이룬 저울과 그 위의 빛나는 점",
    "a perfectly level balance scale standing firm, with a small glowing dot of light floating above its center",
    "the dot of light glows brighter and the beam of the scale shimmers.")],
 [("만족하세요? 이직할 건가요?", "묻는 순서만 바꿔도 답이 바뀝니다"),
  ("첫 질문이 마음의 맥락을", "바꿔 놓기 때문이죠"),
  ("양자 인지 연구는 전국 설문 70개로", "이 순서 효과를 양자 확률로 풀었죠"),
  ("StatUpAI는 데이터에 맞는 검정을", "자동으로 골라 줍니다"),
  ("순서에 흔들리지 않는 분석,", "StatUpAI")]),

''',
59: '''(59, "린다_문제", 3,
 [E("옛 은행 창구, 놋쇠 창살 뒤에 선 은행원",
    "an old bank counter with a clerk standing behind a brass grille, with a ledger and coins on the counter",
    "the coins on the counter glint softly."),
  E("큰 원 안에 들어 있는 작은 원(둘 다인 경우는 한쪽보다 많을 수 없음)",
    "an old diagram of one large circle with a smaller circle drawn completely inside it, the smaller circle lightly shaded",
    "the outline of the small circle glows softly."),
  B("두 물결이 겹치며 밝고 어두운 띠를 만드는 그림(간섭)",
    "two sets of circular waves spreading from two points and overlapping, making bright and dark bands where they meet",
    "the bright bands glow softly and the waves shimmer."),
  B("왼쪽이 더 높은 막대 두 개와 체크 표시(데이터로 계산한 확률)",
    "a simple bar chart of two bars, the left bar clearly taller than the right bar, with a large check mark beside it",
    "the two bars glow softly one after the other and the check mark glows."),
  B("모눈 위에서 위쪽을 똑바로 가리키는 나침반 바늘",
    "a round compass whose needle points steadily straight up, standing on the grid",
    "the needle tip glows and the rim of the compass shimmers.")],
 [("1983년 트버스키와 카너먼의 실험,", "'은행원'과 '은행원이면서 여성운동가'"),
  ("많은 사람이 확률이 더 낮은", "뒤쪽을 더 그럴듯하다고 골랐죠"),
  ("양자 인지는 이 판단 오류를", "양자 확률의 간섭으로 설명합니다"),
  ("StatUpAI는 그럴듯함이 아니라", "데이터로 확률을 계산합니다"),
  ("느낌 대신 숫자로 답하는,", "StatUpAI")]),

''',
62: '''(62, "마음의_중첩", 9,
 [E("사무실 문간에서 반은 책상 쪽, 반은 바깥 길 쪽으로 몸을 돌린 사람",
    "a person standing in an open office doorway, half turned back toward a desk inside and half turned toward an open road outside",
    "the light from the open road glows softly."),
  E("양손에 똑같이 빛나는 등불 두 개를 든 사람",
    "a person holding two old lanterns, one in each hand, both glowing equally",
    "both lantern flames flicker softly."),
  B("화살표가 위와 아래 사이를 가리키는 구(중첩 상태)",
    "a large sphere with an arrow from its center pointing between the top and the bottom",
    "the arrow glows and the sphere shimmers softly."),
  B("가운데 정육면체를 다섯 창에서 바라봄(5개 분석 파이프라인)",
    "one cube in the center seen through five small windows around it, each window showing a different small chart",
    "the five windows glow one after another."),
  B("여러 갈래의 흐린 길 가운데 하나가 또렷해져 위쪽 빛나는 점에 닿음",
    "several faint paths spreading upward, with one of them becoming bright and clear as it reaches a glowing point at the top",
    "the clear path glows brighter from bottom to top.")],
 [("이 회사가 좋으면서도", "떠나고 싶은 마음, 있으시죠"),
  ("마음은 정하기 전까지", "여러 가능성을 함께 품고 있습니다"),
  ("양자 인지는 이런 마음을", "양자 중첩 상태로 표현합니다"),
  ("StatUpAI도 하나의 데이터를", "다섯 가지 파이프라인으로 살펴봅니다"),
  ("가능성은 넓게, 답은 또렷하게,", "StatUpAI")]),

''',
63: '''(63, "양자_인지란", 2,
 [E("옛 책상에 턱을 괴고 지도 위 두 갈래 길을 내려다보는 사람",
    "a thoughtful person resting their chin on one hand at an old desk, looking down at a map with a road that splits into two",
    "the lamp light on the desk flickers softly."),
  E("펼친 옛 책 속, 둥근 물결선에 둘러싸인 사람 옆얼굴 그림",
    "an open old book showing a drawing of a human head in profile surrounded by soft circular wave lines",
    "the wave lines around the head shimmer softly."),
  B("사람 옆얼굴 윤곽 안의 화살표 달린 작은 구와 옆의 종 모양 곡선(양자 확률 모델)",
    "the outline of a human head in profile with a small sphere and arrow inside it, and a smooth bell curve beside the head",
    "the sphere inside the head glows and the bell curve shimmers."),
  B(QC + "와 컴퓨터 칩 사이를 오가는 빛 점(양자·고전 하이브리드)",
    QC + " connected by a line to a square computer chip, with dots of light flowing between them",
    "dots of light flow back and forth along the connecting line."),
  B("꼭대기에 빛나는 과녁이 있는 상승 곡선",
    "a rising line chart with a glowing target point at its top end",
    "the line glows from left to right and the target point glows brighter.")],
 [("사람은 왜 늘 합리적으로만", "판단하지 않을까요?"),
  ("심리학자들은 그 실마리를", "양자역학의 수학에서 찾았습니다"),
  ("뇌가 양자컴퓨터라는 뜻이 아니라,", "양자 확률로 판단을 설명하는 '양자 인지'"),
  ("마음엔 양자 확률, 데이터엔", "StatUpAI의 양자·고전 하이브리드 AI"),
  ("양자의 수학으로 더 정확하게,", "StatUpAI")]),

''',
}
nxt = {56: 57, 59: 60, 62: 63, 63: 64}
for k in (63, 62, 59, 56):  # from the end so earlier indexes stay valid
    a = s.index(f"({k}, ")
    b = s.index(f"({nxt[k]}, ")
    s = s[:a] + NEW[k] + s[b:]

META = {
56: '{"title": "질문의 순서", "story": "묻는 순서만 바꿔도 달라지는 답 (질문 순서 효과)", "quantum": "양자 인지: 측정 효과·비가환성", "strength": "알맞은 검정 자동 선택 (신뢰)", "qc": True, "check": "근거: Wang 외 2014 PNAS, 전국 설문 약 70개 분석. 직장 만족·이직 질문은 이해를 돕는 예시."}',
59: '{"title": "린다 문제", "story": "1983년, 더 그럴듯해 보인 틀린 답 (결합 오류)", "quantum": "양자 인지: 간섭", "strength": "그럴듯함 대신 데이터로 계산 (정확)", "qc": True, "check": "원래 실험(Tversky·Kahneman 1983)의 보기는 \'은행원\'과 \'은행원이면서 여성운동가\'. 양자 설명은 Busemeyer 외 2011."}',
62: '{"title": "마음의 중첩", "story": "좋으면서도 떠나고 싶은 마음", "quantum": "양자 인지: 중첩", "strength": "5개 분석 파이프라인으로 여러 관점 (다각도)", "qc": True}',
63: '{"title": "양자 인지란", "story": "사람은 왜 늘 합리적이지 않을까", "quantum": "양자 인지 소개 + 양자·고전 하이브리드", "strength": "양자·고전 하이브리드 AI로 정확한 분석 (정확)", "qc": True, "check": "\'뇌가 양자컴퓨터라는 뜻이 아님\'을 자막에 분명히 넣음 (양자 인지와 양자 뇌 이론은 다른 분야)."}',
}
for k, v in META.items():
    s, n = re.subn(rf"\n    {k}: \{{[^\n]*\}},\n", f"\n    {k}: {v},\n", s)
    assert n == 1, k
s = s.replace('"""Shorts 52-67, humanities edition v2', '"""Shorts 52-67, humanities edition v3 (12-08: 56/59/62/63 -> quantum cognition)')
open("specs3.py", "w", encoding="utf-8").write(s)
print("patched")
