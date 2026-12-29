# -*- coding: utf-8 -*-
"""Copy the shortform work into the ComfyUI-MCP- repo and generate the 67-short plan doc from the specs."""
import glob, json, os, re, shutil
import lib, specs3, imageio_ffmpeg as I
R = r"D:\Sam_261006\ComfyUI-MCP-"
HOME = os.path.expanduser("~")
WF = os.path.join(HOME, "Downloads", "니키와_이상한_나침반", "숏폼_워크플로_20261207")
DL = os.path.join(HOME, "Downloads", "숏폼")
S = os.path.join(R, "statupai_shorts")
def cp(src, dst):
    os.makedirs(os.path.dirname(dst), exist_ok=True); shutil.copy2(src, dst)
# 1) shortform workflow design + its test results (whole folder)
shutil.copytree(WF, os.path.join(R, "workflows", "shortform_25s"), dirs_exist_ok=True)
# 2) source: current scripts only (backups are replaced by git history; mem*.py only edit Claude's own notes)
skip = re.compile(r"(_pre_|_bak|_old|_motif_v1|^mem)")
n_src = 0
for f in glob.glob("*.py") + glob.glob("*.sh") + ["review_brief.md"]:
    if skip.search(os.path.basename(f)): continue
    cp(f, os.path.join(S, "src", f)); n_src += 1
for f in glob.glob("*.json"):
    cp(f, os.path.join(S, "data", f))
for f in glob.glob("vapi/*.json"):
    cp(f, os.path.join(S, "data", "vapi", os.path.basename(f)))
# 3) plans and progress notes
for f in ("기획표_인문학_52-67.html", "진행상황.md"):
    cp(os.path.join(DL, "_작업자료", f), os.path.join(S, "plans", f))
# 4) results: chosen scene pictures, raw server videos, final shorts (not the user's own 1~3.m4v), QC strips
for f in glob.glob("chosen/*.png"): cp(f, os.path.join(S, "scene_images", os.path.basename(f)))
for f in glob.glob("vids/*.mp4"): cp(f, os.path.join(S, "story_raw", os.path.basename(f)))
finals = sorted(f for f in os.listdir(DL) if re.match(r"\d\d_.+\.mp4$", f))
for f in finals: cp(os.path.join(DL, f), os.path.join(S, "final", f))
for f in glob.glob("vstrips/*.png"): cp(f, os.path.join(S, "qc", "vstrips", os.path.basename(f)))
print("src", n_src, "finals", finals)
# 5) plan doc for all 67 shorts
log = json.load(open("final_log.json", encoding="utf-8"))
def status(sid):
    k = f"{sid:02d}"
    if k in log:
        nfr = I.count_frames_and_secs(os.path.join(DL, os.path.basename(log[k]["out"])))[0]
        st = log[k]["still"]
        return f"완성 ({'30초판' if nfr > 650 else '25초판'}, 정지 그림 장면 {','.join(st) if st else '없음'})"
    n = len(glob.glob(f"chosen/sf67_s{sid:02d}_k*.png"))
    return f"장면 그림 {n}/5 골라짐" if n else "기획만 (그림 전)"
def esc(t): return str(t).replace("|", "\|").replace("\n", " ")
L = ["# StatUpAI 양자 숏폼 67편 기획", "",
     "- 이 문서는 `statupai_shorts/src/specs.py`·`specs2.py`·`specs3.py` 에서 `make_repo.py` 로 뽑았습니다.",
     "- 편마다 장면 5개와 끝 Elixir 카드 1개로 이루어지고, 자막은 장면마다 두 줄입니다.",
     "- 상태는 2026-12-08 기준입니다.", "",
     "| 구간 | 기획 파일 | 내용 |", "|---|---|---|",
     "| 1~34 | specs.py | 기본 홍보 (기능·양자 개념) |", "| 35~51 | specs2.py | 기본 홍보 (성과·비용·신뢰) |",
     "| 52~67 | specs3.py | 인문학 편 「오래된 질문, 양자의 답」 (56·59·62·63 은 양자 인지) |", ""]
sec = None
for sid, name, mus, scenes, caps in lib.all_specs():
    s = "1~34" if sid <= 34 else ("35~51" if sid <= 51 else "52~67")
    if s != sec:
        sec = s; L += [f"## {s}", ""]
    L += [f"### {sid:02d} {name.replace('_', ' ')}", "", f"- 상태: {status(sid)}", f"- 배경음악 스타일 번호: {mus}"]
    m = specs3.META.get(sid) if sid >= 52 else None
    if m:
        for key, lab in (("story", "고전 이야기"), ("quantum", "양자 개념"), ("strength", "StatUpAI 장점")):
            if m.get(key): L.append(f"- {lab}: {esc(m[key])}")
        if m.get("qc"): L.append("- 양자 인지 편")
    L += ["", "| 장면 | 그림 | 자막 |", "|---|---|---|"]
    for k, ((t, title, p), (a, b)) in enumerate(zip(scenes, caps), start=1):
        pic = p.get("ko") if isinstance(p, dict) and p.get("ko") else f"{t}: {title}"
        L.append(f"| {k} | {esc(pic)} | {esc(a)} / {esc(b)} |")
    L.append("| 끝 | Elixir 카드 | Elixir · StatUpAI · 양자·고전 하이브리드 AI 분석 자동화 |")
    L.append("")
os.makedirs(os.path.join(R, "docs"), exist_ok=True)
open(os.path.join(R, "docs", "03_StatUpAI_숏폼_기획_67편.md"), "w", encoding="utf-8").write("\n".join(L))
print("plan doc lines", len(L))
