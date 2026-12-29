# -*- coding: utf-8 -*-
"""usage: python make_plan_html.py <out.html>  -> plan table page for the humanities shorts (specs3)"""
import html, sys
import specs3, templates as TP
out = sys.argv[1]
E = html.escape
b = [0]
for f in TP.FRAMES: b.append(b[-1] + f)
sec = [round(x / 24.0, 1) for x in b]
times = [f"{sec[i]}~{sec[i + 1]}초" for i in range(6)]

css = """
*{box-sizing:border-box}body{margin:0;background:#f4f1ea;color:#1d2433;font-family:'Malgun Gothic','Apple SD Gothic Neo','Noto Sans KR',sans-serif;line-height:1.55;word-break:keep-all;overflow-wrap:anywhere}
.wrap{max-width:1080px;margin:0 auto;padding:32px 24px 64px}
h1{font-size:26px;margin:0 0 4px;letter-spacing:-.5px}.sub{color:#5d6475;margin:0 0 24px;font-size:14px}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin-bottom:16px}
.box{background:#fff;border:1px solid #e2ddd2;border-radius:10px;padding:14px 16px}
.box h3{margin:0 0 6px;font-size:14px;color:#10264a}.box p,.box li{font-size:13.5px;margin:0}.box ul{margin:0;padding-left:18px}
.warn{background:#fff7ec;border-color:#f0c98a}.warn h3{color:#8a5200}
table{width:100%;border-collapse:collapse;background:#fff;font-size:13.5px}
th,td{border-bottom:1px solid #ece8df;padding:8px 10px;text-align:left;vertical-align:top}
th{background:#10264a;color:#fff;font-weight:600;font-size:13px;white-space:nowrap}
.sum td:first-child{font-weight:700;color:#10264a;white-space:nowrap}
.sum td:nth-child(2){white-space:nowrap;font-weight:600}
h2{font-size:18px;margin:36px 0 12px;color:#10264a}
.card{background:#fff;border:1px solid #e2ddd2;border-radius:12px;margin:0 0 18px;overflow:hidden}
.card .hd{display:flex;align-items:baseline;gap:12px;padding:12px 16px;border-bottom:1px solid #ece8df;flex-wrap:wrap}
.card .no{font-size:20px;font-weight:800;color:#10264a}.card .tt{font-size:17px;font-weight:700}
.chip{display:inline-block;font-size:12px;padding:2px 8px;border-radius:99px;background:#eef3fb;color:#24426e;margin-right:4px}
.chip.q{background:#e8f7f6;color:#11605a}.chip.s{background:#f3eefb;color:#55308a}.chip.m{background:#f1f1f1;color:#555}
.card table td{font-size:13.5px}.card table th{background:#f7f5f0;color:#444;font-size:12px}
.t{white-space:nowrap;color:#6b7280;font-size:12px}
.etch{display:inline-block;background:#efe2c6;color:#5b3a1a;border:1px solid #d9c49b;border-radius:6px;padding:1px 7px;font-size:12px;white-space:nowrap}
.bp{display:inline-block;background:#10264a;color:#bfefff;border-radius:6px;padding:1px 7px;font-size:12px;white-space:nowrap}
.qc{display:inline-block;background:#efe7ff;color:#4b2a8c;border:1px solid #cdb9f5;border-radius:6px;padding:1px 7px;font-size:12px;white-space:nowrap;margin-left:6px}
.end{display:inline-block;background:#0b1a33;color:#fff;border-radius:6px;padding:1px 7px;font-size:12px;white-space:nowrap}
.cap{font-weight:600;color:#1d2433}.cap span{display:block}
.note{margin:0;padding:10px 16px;background:#fff7ec;color:#8a5200;font-size:13px;border-top:1px solid #f0c98a}
@media print{body{background:#fff}.card{break-inside:avoid}}
@media (max-width:760px){.grid{grid-template-columns:1fr}}
"""

h = [f"<!DOCTYPE html><html lang='ko'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>"
     f"<title>StatUpAI 양자 숏폼 인문학 편 기획표 (52~67)</title><style>{css}</style></head><body><div class='wrap'>"]
h.append("<h1>StatUpAI 양자 숏폼 · 인문학 편 기획표 (52~67)</h1>")
h.append("<p class='sub'>컨셉 「오래된 질문, 양자의 답」 · 16편 × 약 30초 · 2026-12-08 수정 (양자 인지 4편 넣음, 길이 30초·끝 카드 1초) · 양자 인지 4편은 25초판으로 완성, 나머지 생성 전</p>")
h.append("<div class='grid'>"
         "<div class='box'><h3>흐름</h3><p>고전 이야기 하나 → 양자 개념 하나 → StatUpAI 장점 하나 → Elixir 마무리.<br>"
         "첫 장면 자막은 연도·인물로 시선을 붙잡는 한 줄.</p></div>"
         "<div class='box'><h3>화풍</h3><p><span class='etch'>판화</span> 장면 1~2: 세피아 양피지 위 옛 동판화<br>"
         "<span class='bp'>청사진</span> 장면 3~5: 남색 모눈 청사진<br><span class='end'>끝</span> Elixir 카드 (1~51번과 같음)</p></div>"
         "<div class='box'><h3>규칙</h3><ul><li>그림 속 글자 없음, 이야기는 자막이 맡음</li><li>자막 한 줄 약 20자 이내</li>"
         "<li>명언은 확인된 것만, 일화는 \"전해지죠\"</li><li>StatUpAI 내용은 받은 기사·공식 사이트에 있는 것만</li></ul></div></div>")
h.append("<div class='grid' style='grid-template-columns:1fr 1fr'>"
         "<div class='box warn'><h3>확인할 점</h3><ul><li><b>양자 인지 4편(56·59·62·63)</b>: 뇌가 양자컴퓨터라는 뜻이 아니라, 양자 확률의 수학으로 사람의 판단을 설명하는 연구라는 선을 지킴. StatUpAI가 양자 인지를 쓴다고는 말하지 않고, 사람 판단의 흔들림 → 데이터 분석의 장점으로만 잇는다.</li>"
         "<li><b>64번</b>: 병원 폐쇄망(온프레미스) 설치에서도 양자 기능까지 쓸 수 있는지 회사 확인 필요. 안 되면 장면 4 자막 수정.</li>"
         "<li><b>54번</b>: 국제특허는 자료에 PCT로 나와 있어 '출원'으로 적음.</li>"
         "<li><b>64번</b> 인용 출처: 히포크라테스 전집 『유행병』 1권 \"돕거나, 적어도 해치지 말라\".</li>"
         "<li><b>55·66번</b>: 전해지는 이야기라 \"전해지죠\"로 적음.</li></ul></div>"
         "<div class='box'><h3>앞선 초안에서 바뀐 점</h3><ul><li><b>12-08</b>: 길이 약 25초 → <b>약 30초</b> (장면 1~5를 같은 비율로 1.32배), 끝 Elixir 카드 3초 → <b>1초</b></li><li><b>12-08</b>: 하이젠베르크의 측정·시지프스의 바위·장자의 나비꿈·헤라클레이토스의 강 → <b>양자 인지</b> 4편 (질문의 순서·린다 문제·마음의 중첩·양자 인지란)</li>"
         "<li>보르헤스의 갈림길 → <b>피타고라스의 화음</b> (간섭)</li>"
         "<li>아리아드네의 실 → <b>인드라망</b> (얽힘)</li>"
         "<li>그림 속 영어 제목 삭제, 판화 → 청사진 두 화풍</li>"
         "<li>히포크라테스 인용을 원문에 맞게, '신뢰구간' → 자료에 있는 '검정'으로</li></ul></div></div>")

QCB = lambda m: "<span class='qc'>양자 인지</span>" if m.get('qc') else ''
h.append("<h2>한눈에 보기</h2><table class='sum'><tr><th>번호</th><th>제목</th><th>고전 이야기</th><th>양자 개념</th><th>StatUpAI 장점</th><th>음악</th></tr>")
for s in specs3.SPECS:
    m = specs3.META[s[0]]
    h.append(f"<tr><td>{s[0]}</td><td><b>{E(m['title'])}</b>{QCB(m)}</td><td>{E(m['story'])}</td><td>{E(m['quantum'])}</td>"
             f"<td>{E(m['strength'])}</td><td>{E(specs3.MUSIC_KO[s[2]])}</td></tr>")
h.append("</table>")

h.append("<h2>편별 장면과 자막</h2>")
for s in specs3.SPECS:
    sid, name, mus, scenes, caps = s
    m = specs3.META[sid]
    h.append(f"<div class='card'><div class='hd'><span class='no'>{sid}</span><span class='tt'>{E(m['title'])}</span>{QCB(m)}"
             f"<span><span class='chip q'>양자: {E(m['quantum'])}</span><span class='chip s'>장점: {E(m['strength'])}</span>"
             f"<span class='chip m'>음악: {E(specs3.MUSIC_KO[mus])}</span></span></div>")
    h.append("<table><tr><th style='width:52px'>장면</th><th style='width:92px'>시간</th><th style='width:64px'>화풍</th><th>그림</th><th style='width:38%'>자막</th></tr>")
    for k, ((t, _, p), (c1, c2)) in enumerate(zip(scenes, caps)):
        badge = "<span class='etch'>판화</span>" if t == "etch" else "<span class='bp'>청사진</span>"
        h.append(f"<tr><td>{k + 1}</td><td class='t'>{times[k]}</td><td>{badge}</td><td>{E(p['ko'])}</td>"
                 f"<td class='cap'><span>{E(c1)}</span><span>{E(c2)}</span></td></tr>")
    h.append(f"<tr><td>끝</td><td class='t'>{times[5]}</td><td><span class='end'>카드</span></td><td>Elixir 마무리 카드</td>"
             "<td class='cap'><span>Elixir</span><span style='font-weight:400;color:#5d6475'>StatUpAI · 양자·고전 하이브리드 AI 분석 자동화</span></td></tr>")
    h.append("</table>")
    if m.get("check"):
        h.append(f"<p class='note'>확인: {E(m['check'])}</p>")
    h.append("</div>")
h.append("</div></body></html>")
open(out, "w", encoding="utf-8").write("".join(h))
print(out)
