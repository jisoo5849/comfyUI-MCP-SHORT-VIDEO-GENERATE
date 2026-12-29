"""67편 기획 검토 문서 만들기 (일반 홍보 01~51 + 인문학 홍보 52~67).

  <sec_env python> -X utf8 build_review_doc.py [--plans <키트 output/plans>] [--review <review 폴더>] [--out <md>]

- 기획(키트 output/plans/sNN.json)과 편마다 검토 기록(shortkit_batch/review/sNN.json)을 읽어 한 문서로 모은다.
- 점검기(plan_check.py --json)를 다시 돌려 오류·경고·길이 어림을 함께 싣는다.
- '확인 필요'는 기획 파일이 아니라 이 문서에만 싣는다(키트 규칙 5번: 자막에 찍히지 않게).
"""
import argparse
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KIT = r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1"
N = 67   # 사용자 12-08: 새 주제 68~70 은 만들지 않음(초안은 shortkit_batch/dropped/)


def esc(s) -> str:
    return str(s if s is not None else "").replace("|", "\\|").replace("\n", " ").strip()


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except Exception:  # noqa: BLE001
        return None


def run_check(plans_dir: str) -> dict:
    cmd = [sys.executable, "-X", "utf8", os.path.join(HERE, "plan_check.py"), plans_dir, "--json"]
    p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    try:
        rows = json.loads(p.stdout)
    except Exception:  # noqa: BLE001
        return {}
    return {os.path.basename(r["file"]): r for r in rows}


def domain_ko(d: str) -> str:
    return {"academic": "학계", "industry": "산업"}.get(d, d or "?")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--plans", default=os.path.join(KIT, "output", "plans"))
    ap.add_argument("--review", default=os.path.join(HERE, "review"))
    ap.add_argument("--source", default=os.path.join(HERE, "source", "plans70_source.json"))
    ap.add_argument("--out", default=os.path.join(os.path.dirname(HERE), "docs", "08_숏폼키트_67편_기획_검토.md"))
    ap.add_argument("--date", default="2026-12-08")
    a = ap.parse_args()

    src = {x["id"]: x for x in (load(a.source) or [])}
    chk = run_check(a.plans)
    shorts = []
    for i in range(1, N + 1):
        name = f"s{i:02d}.json"
        shorts.append({"id": i, "name": name, "plan": load(os.path.join(a.plans, name)),
                       "rev": load(os.path.join(a.review, name)) or {}, "chk": chk.get(name, {}), "src": src.get(i, {})})

    missing = [s["id"] for s in shorts if not s["plan"]]
    err_files = [s["id"] for s in shorts if s["chk"].get("errors")]
    warn_total = sum(len(s["chk"].get("warnings") or []) for s in shorts)

    L = []
    L += ["# 숏폼 키트 67편 기획 검토", ""]
    L += ["- 키트 규칙(`rules/message_rules.md`)에 맞게 고친 67편 기획(일반 홍보 01~51, 인문학 홍보 52~67)을 모은 문서입니다.",
          "- 기획 파일은 키트 `output/plans/sNN.json`, 편마다 검토 기록은 `shortkit_batch/review/sNN.json` 입니다.",
          f"- 만든 날: {a.date}, 점검기 결과: 기획 {N - len(missing)}편, 오류 있는 편 {len(err_files)}개, 경고 합계 {warn_total}건.",
          "- 사용자 결정(12-08): 67편은 우리 계획대로 생성, 매 편 끝에 Elixir 카드 1초, GPU 승인 생략, 새 주제 3편은 생성하지 않음.",
          "- 그래서 '확인 필요' 주장도 계획대로 둔 채 생성합니다. 아래 2장 목록은 공개 전에 사실 확인용입니다.",
          "- '확인 필요'는 자막에 찍히지 않게 기획 파일이 아니라 이 문서에만 적었습니다(규칙 5번).", ""]
    if missing:
        L += [f"- 빠진 기획: {', '.join(f'{x:02d}' for x in missing)}", ""]
    if err_files:
        L += [f"- 오류가 남은 기획: {', '.join(f'{x:02d}' for x in err_files)}", ""]

    # 1. 한눈에 보기
    L += ["## 1. 한눈에 보기", "",
          "| 번호 | 제목 | 옛 제목 | 결말 가치 | 길이 어림(초) | 확인 필요 | 경고 |",
          "|---|---|---|---|---|---|---|"]
    for s in shorts:
        p, r, c = s["plan"] or {}, s["rev"], s["chk"].get("info") or {}
        need = [f for f in r.get("facts") or [] if f.get("status") == "확인 필요"]
        est = f"{c.get('est_sec', '?')}~{c.get('est_sec_high', '?')}" if c else "?"
        L.append(f"| {s['id']:02d} | {esc(p.get('title'))} | {esc(r.get('old_title') or s['src'].get('title', ''))} | "
                 f"{domain_ko(r.get('value_domain'))} | {est} | {len(need)} | {len(s['chk'].get('warnings') or [])} |")
    L.append("")

    # 2. 정해 주실 것
    L += ["## 2. 공개 전 확인할 것", ""]
    company, other, verified = [], [], []
    for s in shorts:
        for f in s["rev"].get("facts") or []:
            row = (s["id"], f)
            if f.get("status") == "확인 필요":
                (company if "회사" in str(f.get("kind")) or "제품" in str(f.get("kind")) else other).append(row)
            elif f.get("status") == "확인됨":
                verified.append(row)
    L += ["### 2.1 확인 필요 — 회사·제품 주장", "",
          "- 웹으로 확인할 수 없는 회사 실적·기능 주장입니다. 계획대로 넣어 생성했으니, 공개 전에 사실인지 확인해 주세요.", ""]
    L += [f"- {i:02d}편 컷 {f.get('cut')}: 확인 필요 — {esc(f.get('reason'))}\n  - 예: \"{esc(f.get('text'))}\"" for i, f in company] or ["- 없음"]
    L += ["", "### 2.2 확인 필요 — 그 밖", ""]
    L += [f"- {i:02d}편 컷 {f.get('cut')}: 확인 필요 — {esc(f.get('kind'))}, {esc(f.get('reason'))}\n  - 예: \"{esc(f.get('text'))}\"" for i, f in other] or ["- 없음"]
    L += ["", "### 2.3 결말 가치를 고른 편 (원래 기획이 학계·산업을 정하지 않음)", "",
          "| 번호 | 원래 | 고른 가치 | 이유 |", "|---|---|---|---|"]
    for s in shorts:
        orig = s["src"].get("value_domain")
        if orig in ("both", "unclear"):
            L.append(f"| {s['id']:02d} | {'둘 다' if orig == 'both' else '안 정함'} | {domain_ko(s['rev'].get('value_domain'))} | {esc(s['rev'].get('value_reason'))} |")
    L += ["", "### 2.4 웹으로 확인한 사실", "", "| 번호 | 컷 | 문장 | 출처 |", "|---|---|---|---|"]
    for i, f in verified:
        L.append(f"| {i:02d} | {f.get('cut')} | {esc(f.get('text'))} | {esc(f.get('source'))} |")
    L.append("")

    # 3. 편별 기획
    L += ["## 3. 편별 기획", ""]
    for s in shorts:
        p, r = s["plan"], s["rev"]
        L += [f"### {s['id']:02d} {esc((p or {}).get('title') or '(없음)')}", ""]
        if not p:
            L += ["- 기획 파일이 없습니다.", ""]
            continue
        L.append(f"- 옛 제목: {esc(r.get('old_title') or s['src'].get('title', '') or '없음(새 주제)')}")
        L.append(f"- 결말 가치: {domain_ko(r.get('value_domain'))} — {esc(r.get('value_reason'))}")
        info = s["chk"].get("info") or {}
        if info:
            L.append(f"- 길이 어림 {info.get('est_sec')}~{info.get('est_sec_high')}초, 컷별 대사 글자 {info.get('chars')}, 자막 최대 폭 {info.get('max_width')}px")
        L += ["", "| 컷 | 자막(대사) | 장면 | 움직임 |", "|---|---|---|---|"]
        for k, c in enumerate(p.get("cuts") or [], 1):
            L.append(f"| {k} | {esc(c.get('subtitle'))} | {esc(c.get('scene'))} | {esc(c.get('motion'))} |")
        L.append("")
        need = [f for f in r.get("facts") or [] if f.get("status") == "확인 필요"]
        if need:
            L.append("- 확인 필요:")
            L += [f"  - 컷 {f.get('cut')}: 확인 필요 — {esc(f.get('reason'))}" for f in need]
        sr = r.get("speed_rewrites") or []
        if sr:
            L.append("- 속도 문구 바꿈:")
            L += [f"  - \"{esc(x.get('old'))}\" → \"{esc(x.get('new'))}\"" for x in sr]
        ch = r.get("changes") or []
        if ch:
            L.append("- 옛 기획과 달라진 점:")
            L += [f"  - {esc(x)}" for x in ch]
        errs, warns = s["chk"].get("errors") or [], s["chk"].get("warnings") or []
        if errs:
            L.append("- 점검기 오류:")
            L += [f"  - {esc(x)}" for x in errs]
        if warns:
            L.append("- 점검기 경고:")
            L += [f"  - {esc(x)}" for x in warns]
        kept = r.get("warnings_kept") or []
        if kept:
            L.append("- 남긴 경고와 이유:")
            L += [f"  - {esc(x)}" for x in kept]
        notes = r.get("notes") or []
        if notes:
            L.append("- 참고:")
            L += [f"  - {esc(x)}" for x in notes]
        L.append("")

    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    with open(a.out, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L).rstrip() + "\n")
    print(f"썼음: {a.out}  (기획 {N - len(missing)}편, 오류 편 {len(err_files)}, 경고 {warn_total}, "
          f"확인 필요 회사·제품 {len(company)} / 그 밖 {len(other)}, 확인됨 {len(verified)})")


if __name__ == "__main__":
    main()
