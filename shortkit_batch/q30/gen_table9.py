"""30편 기획연출안 HTML 만들기 — 9비트판 (2026-12-14, gen_table.py 를 고친 사본).

  python -X utf8 gen_table9.py <한글 기획 폴더> <영문 기획 폴더> <meta 폴더> <점검 결과 json> <out.html> [자막 없이 보기 json]

- 한글 기획(plans_q30/q##.json)·영문 기획(plans_q30_en)·연출 메모(meta/q##.json)를 읽는다. 파일이 정본.
- 점검 결과 json = plan_check_q30.py --json 출력(길이 어림·그래프 컷·StatUpAi 컷).
- 자막 없이 보기 json(선택) = {"q01": {"story": "...", "match": "맞음 — ..."}, ...}: 마지막 검수에서
  자막을 가리고 영문 장면·움직임만 읽은 시청자가 이해한 이야기. 편마다 카드에 보여 준다.
"""
import html
import json
import os
import re
import sys

ko_dir, en_dir, meta_dir, check_path, out = sys.argv[1:6]
blind = {}
if len(sys.argv) > 6:
    try:
        blind = json.load(open(sys.argv[6], encoding="utf-8"))
    except Exception:  # noqa: BLE001
        blind = {}
checks = {}
try:
    for r in json.load(open(check_path, encoding="utf-8")):
        checks[os.path.basename(r["file"])[:-5]] = r
except Exception:  # noqa: BLE001
    pass
e = lambda s: html.escape(str(s if s is not None else ""))
VAL = {"academia": "학계 · SCI급 논문", "industry": "산업 · 솔루션 AI 모델"}
MANDATED = {"q16": "사용자 요청 편", "q17": "사용자 요청 편"}


def jload(p):
    try:
        return json.load(open(p, encoding="utf-8-sig"))
    except Exception:  # noqa: BLE001
        return None


def spoken_chars(sub: str) -> int:
    s = re.sub(r"(?i)stat\s*up\s*ai", "스탯업에이아이", sub.replace(" / ", " "))
    return len(re.sub(r"\s", "", s))


def act_label(a: int, grp: str) -> str:
    return {1: "주제", 2: "스토리", 3: "장점"}.get(a, "")


def link(s):
    s = str(s or "")
    return f"<a href='{e(s)}' target='_blank' rel='noopener'>{e(s[:90])}{'…' if len(s) > 90 else ''}</a>" if s.startswith("http") else e(s)


ids = sorted(f[:-5] for f in os.listdir(ko_dir) if re.fullmatch(r"q\d\d\.json", f))
rows, cards, n_conf, n_comp = [], [], 0, 0
for i in ids:
    p = jload(os.path.join(ko_dir, i + ".json")) or {"title": "(읽기 실패)", "cuts": []}
    en = jload(os.path.join(en_dir, i + ".json")) or {"cuts": []}
    m = jload(os.path.join(meta_dir, i + ".json")) or {}
    ck = checks.get(i, {})
    info = ck.get("info", {})
    grp = "H" if int(i[1:]) <= 15 else "A"
    grp_name = "인문학" if grp == "H" else "양자 알고리즘"
    val = VAL.get(m.get("value"), m.get("value", ""))
    est = f"{info.get('est_sec', '?')}~{info.get('est_sec_high', '?')}초" if info else ""
    acts = [{"주제": 1, "스토리": 2, "장점": 3}.get(str(x), 0) for x in (m.get("beats") or [])] or (m.get("acts") or [])
    vis = {int(v.get("cut", 0)): v for v in (m.get("visuals") or []) if isinstance(v, dict) and str(v.get("cut", "")).isdigit()}
    gcuts = set(info.get("graph_cuts") or [])
    for k, v in vis.items():
        if str(v.get("kind", "")).lower() in ("graph", "table", "diagram"):
            gcuts.add(k)
    n_cuts = len(p.get("cuts") or [])
    strip = "".join(f"<i class='a{acts[k] if k < len(acts) else 0}'></i>" for k in range(n_cuts))
    badge = f"<span class='chip r'>{e(MANDATED[i])}</span>" if i in MANDATED else ""
    rows.append(f"<tr><td class='t'><a href='#{e(i)}'>{e(i[1:])}</a></td><td><b>{e(p.get('title'))}</b>{' ' + badge if badge else ''}"
                f"<div class='strip'>{strip}</div></td><td class='nw'>{grp_name}</td><td>{e(m.get('bridge'))}</td>"
                f"<td>{e(val)}</td><td class='t'>{len(gcuts)}컷</td><td class='t'>{e(est)}</td></tr>")
    body = []
    for k, c in enumerate(p.get("cuts") or [], 1):
        up, _, low = str(c.get("subtitle", "")).partition(" / ")
        a = acts[k - 1] if k - 1 < len(acts) else 0
        v = vis.get(k, {})
        reads = f"<div class='reads'>자막 없이 보면: {e(v.get('reads_as'))}</div>" if v.get("reads_as") else ""
        gb = "<span class='gb'>그래프·표</span>" if k in gcuts else ""
        cap = (f"<span>{e(up)}</span><span>{e(low)}</span>").replace("StatUpAi", "<b class='brand'>StatUpAi</b>")
        body.append(f"<tr class='r{a}'><td class='t'><b>{k}</b><br><span class='act a{a}'>{e(act_label(a, grp))}</span><br>{spoken_chars(c.get('subtitle', ''))}자</td>"
                    f"<td class='cap'>{cap}</td><td>{gb}{e(c.get('scene'))}{reads}</td><td>{e(c.get('motion'))}</td></tr>")
    en_rows = "".join(f"<tr><td class='t'>{k}</td><td>{e(c.get('scene'))}</td><td>{e(c.get('motion'))}</td></tr>"
                      for k, c in enumerate(en.get("cuts") or [], 1))
    conf = m.get("to_confirm") or []
    comp = [x for x in conf if "회사" in str(x.get("reason", ""))]
    n_conf += len(conf)
    n_comp += len(comp)
    conf_html = "".join(f"<li>컷 {e(x.get('cut'))}: {e(x.get('reason'))}</li>" for x in conf) or "<li>없음</li>"
    ver = m.get("verified") or []
    ver_html = "".join(f"<li>컷 {e(x.get('cut'))}: {e(x.get('sentence'))} — {link(x.get('source'))}</li>" for x in ver) or "<li>없음</li>"
    bl = blind.get(i) or {}
    blind_html = (f"<div class='blind'><b>자막 없이 본 시청자의 이해</b> <span class='bm'>{e(bl.get('match'))}</span>"
                  f"<p>{e(bl.get('story'))}</p></div>") if bl.get("story") else ""
    cards.append(f"""<div class='card' id='{e(i)}'><div class='hd'><span class='no'>{e(i[1:])}</span><span class='tt'>{e(p.get('title'))}</span>
<span class='chip {'s' if grp == 'H' else 'q'}'>{grp_name}</span><span class='chip'>{e(val)}</span>{badge}<span class='chip m'>그래프·표 {len(gcuts)}컷</span><span class='chip m'>{e(est)}</span></div>
<div class='flow'><div><b>스토리</b>{e(m.get('concept'))}</div><div><b>컷 7 다리</b>{e(m.get('bridge'))}</div><div><b>장점(컷 8~9)</b>{e(m.get('advantage'))}</div></div>
<table><tr><th>컷</th><th>자막·대사</th><th>장면 (그림)</th><th>움직임</th></tr>{''.join(body)}</table>
{blind_html}
<details><summary>영문 장면·움직임 (키트에 --no-llm 으로 바로 넣는 글)</summary><table class='en'><tr><th>컷</th><th>scene</th><th>motion</th></tr>{en_rows}</table></details>
<div class='note'><b>확인 필요</b><ul>{conf_html}</ul></div>
<details class='src'><summary>확인한 사실·출처 {len(ver)}건</summary><ul>{ver_html}</ul></details></div>""")

style = """*{box-sizing:border-box}body{margin:0;background:#f4f1ea;color:#1d2433;font-family:'Malgun Gothic','Apple SD Gothic Neo','Noto Sans KR',sans-serif;line-height:1.55;word-break:keep-all;overflow-wrap:anywhere}
.wrap{max-width:1240px;margin:0 auto;padding:32px 24px 64px}h1{font-size:26px;margin:0 0 4px}.sub{color:#5d6475;margin:0 0 20px;font-size:14px}
.grid{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-bottom:16px}.box{background:#fff;border:1px solid #e2ddd2;border-radius:10px;padding:14px 16px}
.box h3{margin:0 0 6px;font-size:14px;color:#10264a}.box p,.box li{font-size:13px;margin:0}.box ul{margin:0;padding-left:18px}
table{width:100%;border-collapse:collapse;background:#fff;font-size:13.5px}th,td{border-bottom:1px solid #ece8df;padding:8px 10px;text-align:left;vertical-align:top}
th{background:#10264a;color:#fff;font-weight:600;font-size:13px;white-space:nowrap}h2{font-size:18px;margin:32px 0 12px;color:#10264a}
.card{background:#fff;border:1px solid #e2ddd2;border-radius:12px;margin:0 0 20px;overflow:hidden}
.card .hd{display:flex;align-items:baseline;gap:10px;padding:12px 16px;border-bottom:1px solid #ece8df;flex-wrap:wrap}
.card .no{font-size:20px;font-weight:800;color:#10264a}.card .tt{font-size:17px;font-weight:700}
.chip{display:inline-block;font-size:12px;padding:2px 8px;border-radius:99px;background:#eef3fb;color:#24426e}
.chip.q{background:#e8f7f6;color:#11605a}.chip.s{background:#f3eefb;color:#55308a}.chip.m{background:#f1f1f1;color:#555}.chip.r{background:#ffe9e4;color:#a33a1f;font-weight:700}
.flow{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-bottom:1px solid #ece8df}.flow div{padding:10px 14px;font-size:13px;border-right:1px solid #ece8df}
.flow div:last-child{border-right:0}.flow b{display:block;font-size:12px;color:#10264a;margin-bottom:2px}
.flow div:nth-child(1){background:#f5f3fc}.flow div:nth-child(2){background:#eaf8f6}.flow div:nth-child(3){background:#fff6ea}
.card table th{background:#f7f5f0;color:#444;font-size:12px}.t{white-space:nowrap;color:#6b7280;font-size:12px}.nw{white-space:nowrap}
.cap{font-weight:600;color:#1d2433;min-width:230px}.cap span{display:block}.brand{color:#0f7a6c}
.act{display:inline-block;font-size:11px;padding:1px 6px;border-radius:6px;margin:2px 0;white-space:nowrap}
.act.a1{background:#ece7fa;color:#55308a}.act.a2{background:#dff5f1;color:#0f6b5f}.act.a3{background:#ffefd9;color:#8a5200}
tr.r2 td{background:#f7fcfb}tr.r3 td{background:#fffaf2}
.gb{display:inline-block;font-size:11px;padding:0 6px;margin-right:6px;border-radius:6px;background:#10264a;color:#fff}
.reads{margin-top:6px;font-size:12px;color:#5d6475;border-left:3px solid #cfe9e4;padding-left:8px}
.strip{display:flex;gap:2px;margin-top:4px}.strip i{display:block;width:16px;height:6px;border-radius:2px;background:#ddd}
.strip i.a1{background:#b9a6e8}.strip i.a2{background:#62c4b3}.strip i.a3{background:#f2b45c}
details{border-top:1px solid #ece8df}details summary{cursor:pointer;padding:8px 16px;font-size:13px;color:#24426e}
table.en td{font-size:12.5px;color:#333}
.note{margin:0;padding:10px 16px;background:#fff7ec;color:#8a5200;font-size:13px;border-top:1px solid #f0c98a}
.src{background:#f6f8fb;color:#3b4a63;font-size:12.5px}.src ul{margin:0 0 8px;padding:0 16px 0 34px}
.blind{padding:10px 16px;background:#eef6f4;border-top:1px solid #cfe9e4;font-size:13px;color:#24423d}.blind p{margin:4px 0 0}
.bm{display:inline-block;margin-left:6px;font-size:12px;color:#0f6b5f}
.note ul{margin:4px 0 0;padding-left:18px}a{color:#24426e}
.legend span{display:inline-block;margin-right:8px}.legend i{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:4px}
@media print{body{background:#fff}.card{break-inside:avoid}details{display:block}}@media (max-width:900px){.grid{grid-template-columns:1fr 1fr}.flow{grid-template-columns:1fr}}"""

h = f"""<!DOCTYPE html><html lang='ko'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'>
<title>StatUpAi 양자 숏폼 30편 기획연출안 9비트판</title><style>{style}</style></head><body><div class='wrap'>
<h1>StatUpAi 양자 숏폼 30편 기획연출안 — 9비트판</h1><p class='sub'>2026-12-14 · 9컷 약 39~40초(어림) · 숏폼 기초 키트 v0.1 형식 · 01~15 양자 관련 인문학 편 · 16~30 양자 알고리즘 편(16·17은 요청 편) · 생성은 메인 PC 에서</p>
<div class='grid'>
<div class='box'><h3>연출 방향 (참고: 3번 영상)</h3><ul><li>슈뢰딩거의 고양이 영상처럼 컷 하나에 개념 하나를 도식으로 보여 줌</li><li>그림체만 클레이 미니어처(키트 기본값)</li><li>편마다 그래프·표 3컷 이상, 결론은 비교 그래프로</li><li>그림 속 글자·숫자·사람은 넣지 않음 → 색·모양·화살표로 뜻을 전함</li></ul></div>
<div class='box'><h3>자막 흐름</h3><p class='legend'><span><i style='background:#b9a6e8'></i>컷 1 던지는 주제</span><span><i style='background:#62c4b3'></i>컷 2~7 스토리</span><span><i style='background:#f2b45c'></i>컷 8~9 StatUpAi 장점</span></p>
<ul><li>컷 7 이 이야기의 교훈을 데이터 쪽으로 돌리고, StatUpAi 는 컷 8 에서 처음 나옴</li><li>장점은 스토리 속 원리 때문에 정확해지는 것, 마지막 컷은 고객 가치</li></ul></div>
<div class='box'><h3>공통 기호</h3><ul><li>StatUpAi = 민트빛 둥근 하얀 분석 상자(뚜껑에 금빛 화살표 유리 구슬)</li><li>큐비트 = 금빛 화살표가 든 유리 구슬</li><li>민트·초록 = 정확, 산호·빨강 = 오차, 회색 = 예전 방식</li></ul></div>
<div class='box'><h3>검수와 확인 필요</h3><ul><li>자막: 편마다 작성 → 사실·흐름 검수 → 고침, 30편 교차 검수 두 번. 장면: 편마다 작성 → 자막 없이 보기·생성 가능성·공통 기호 검수 → 고침, 30편 교차 점검</li>
<li>확인 필요 모두 {n_conf}건, 그중 회사 확인 {n_comp}건(편마다 노란 칸). 제품 기능 문장은 회사 확인 뒤 공개</li></ul></div>
</div>
<h2>한눈에 보기</h2><table><tr><th>번호</th><th>제목 · 비트 구성</th><th>묶음</th><th>컷 7 다리</th><th>고객 가치</th><th>그래프·표</th><th>길이 어림</th></tr>{''.join(rows)}</table>
<h2>편별 기획연출안</h2>{''.join(cards)}</div></body></html>"""
open(out, "w", encoding="utf-8").write(h)
print(out, len(ids), "편, 확인 필요", n_conf, "건(회사", n_comp, "건)")
