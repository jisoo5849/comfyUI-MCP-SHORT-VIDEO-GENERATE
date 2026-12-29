"""자막을 말 속도에 맞춰 짧은 구(句) 단위로 영상에 굽는다(개발 PC, ffmpeg+libass, GPU 안 씀). qw01 전용.
12-10 사용자 지시: "대사 속도에 맞춰 자막도 짧게 짧게 끊고 폰트도 조금 더 키움", 흰 글자에 검은 테두리.
- 입력 영상은 자막 없이 만든 것(workflows/shorts_kit_api_v6_M*.json). 기획 JSON 각 컷의 'phrases'(없으면 subtitle 을 '/'로 나눔)를 한 번에 한 구씩 보인다.
- 구 경계 시각: 컷 대사 길이를 글자 수 비율로 나눈 추정값을, 목소리 파일의 쉼(silencedetect) 가운데로 0.8초 안에서 맞춘다(12-11 0.5→0.8, 읽는 대사는 덩어리마다 쉼표).
- 결과: <이름>_sub.mp4(목소리판), <이름>_sub_bgm_only.mp4(BGM판). 원본은 그대로 둔다.
사용(키트 폴더에서):
  python -I output/qw01/tools/burn_subs.py --mp4 <자막 없는 mp4> --plan <기획 json> --cutlist <cutlist.txt> --workflow <쓴 워크플로우> [--cover-old]
  --cover-old: 이미 자막이 박힌 예전 영상으로 미리보기할 때 예전 자막 띠를 흐리게 덮는다(시험용).
"""
import argparse, json, re, subprocess, sys
from pathlib import Path

KIT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(KIT / 'tools'))
import fix_voice as fv  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent))

ap = argparse.ArgumentParser()
ap.add_argument('--mp4', required=True); ap.add_argument('--plan', required=True); ap.add_argument('--cutlist', required=True)
ap.add_argument('--voice'); ap.add_argument('--bgm')
ap.add_argument('--size', type=int, default=80); ap.add_argument('--outline', type=float, default=7)  # 12-11 사용자 승인: 모바일 시인성 → Black·테두리 7
ap.add_argument('--center', type=float, default=0.55, help='자막 세로 가운데 위치(화면 높이 비율). 12-10 참고 쇼츠 맞춤으로 0.73 → 0.55')
ap.add_argument('--workflow', help='영상을 만든 워크플로우(컷 여유·fps 읽기). 기본: 키트 원본')
ap.add_argument('--no-loudnorm', action='store_true', help='음량 고르기 끄기(기본: loudnorm I=-14 LRA=3 TP=-1.5)')
ap.add_argument('--font', default='Noto Sans KR Black'); ap.add_argument('--cover-old', action='store_true')
ap.add_argument('--fontsdir', help='12-21 이 PC: 가변 글꼴만 있어 libass 가 Black 을 못 찾음 → 고정 Black 글꼴 파일이 든 폴더(작업 폴더 _fonts 로 복사해 씀)')
ap.add_argument('--bgm-only', action='store_true', help='대사 삭제본(_sub_bgm_only.mp4)도 만들기. 12-16 사용자: 앞으로 안 만듦 → 기본 끔')
a = ap.parse_args()

mp4 = Path(a.mp4).resolve(); m = fv.NUM_RE.match(mp4.name)
voice = Path(a.voice) if a.voice else mp4.with_name(f"{m['base']}_voice_{m['num']}.flac")
bgm = Path(a.bgm) if a.bgm else mp4.with_name(f"{m['base']}_bgm_{m['num']}.flac")
plan = json.loads(Path(a.plan).read_text(encoding='utf-8'))
api = fv.rw.load_json(Path(a.workflow) if a.workflow else fv.WF)
rows = [r for r in (fv.rw.LINE.match(x) for x in Path(a.cutlist).read_text(encoding='utf-8').splitlines()) if r]
if len(rows) != len(plan['cuts']):
    sys.exit(f'컷 수가 다름: cutlist {len(rows)} / 기획 {len(plan["cuts"])}')
cuts = [fv.cut_info(a.cutlist, i, api) for i in range(1, len(rows) + 1)]


# 12-11: 읽는 대사(subtitle 칸)는 build_v32 가 덩어리마다 쉼표를 넣고 read_map.json 으로 읽기를 바꿔 만든다. 같은 표로 대조·무게 계산.
READ_MAP = {k: v for k, v in json.loads((Path(__file__).with_name('read_map.json')).read_text(encoding='utf-8')).items() if not k.startswith('_')}
# 12-18: 기획 JSON 의 'read_map'(화면 글 → 읽는 말, 예: "1번"→"일 번")도 함께 씀. 그 편에만 적용.
READ_MAP.update(plan.get('read_map') or {})


def read_form(s):
    for k, v in READ_MAP.items():
        s = s.replace(k, v)
    return s


def weight(s):  # 읽는 시간 비율: 한글 음절 1, 영문 글자 1(SCI·StatUpAI 실측 근사, 12-11 0.6→1), 숫자 0.6, 공백·문장부호 0
    s = read_form(s)
    return sum(1 if '가' <= ch <= '힣' or ('A' <= ch <= 'z' and ch.isalpha()) else (0.6 if ch.isalnum() else 0) for ch in s)


def norm(s):  # 12-21: 컷 끝 마침표는 화면에 쓰지 않으므로(팀원 문서 '문장부호') 마침표도 무시. 보완본처럼 읽는 대사에 마침표가 있는 기획용
    return re.sub(r'[\s/,.]', '', s)


err = subprocess.run(['ffmpeg', '-hide_banner', '-i', str(voice), '-af', 'silencedetect=n=-40dB:d=0.1', '-f', 'null', '-'],
                     capture_output=True, text=True, encoding='utf-8', errors='replace').stderr
st = [float(x) for x in re.findall(r'silence_start: ([0-9.]+)', err)]
en = [float(x) for x in re.findall(r'silence_end: ([0-9.]+)', err)]
mids = [(s + e) / 2 for s, e in zip(st, en)]
ends = dict(zip(mids, en))

events = []
for i, (c, ci) in enumerate(zip(plan['cuts'], cuts), 1):
    ph = c.get('phrases') or [x.strip() for x in c['subtitle'].split('/')]
    if norm(read_form(''.join(ph))) != norm(c['subtitle']):
        sys.exit(f'컷 {i}: phrases 를 이은 글이 subtitle(읽는 대사)과 다름 → 자막과 목소리가 어긋남')
    S, sp, E = ci['start'], ci['speech'], ci['start'] + ci['dur']
    tail = [s0 for s0, e0 in zip(st, en) if S + 0.5 < s0 < E and e0 >= E - 0.15]  # 12-11: 실제 말 끝 = 컷 끝까지 이어지는 쉼의 시작
    if tail:                                                                     # (엔딩 컷은 밝은 목소리로 다시 만들어 잰 길이와 다름)
        sp = tail[0] - S
    tw = sum(weight(p) for p in ph) or 1
    T, acc = [S], 0
    for p in ph[:-1]:
        acc += weight(p)
        est = S + sp * acc / tw
        near = [x for x in mids if S + 0.2 < x < S + sp + 0.3 and ends[x] < S + sp - 0.1 and  # 12-11: 컷 끝 쉼(말 끝난 뒤)에 붙지 않게
                 abs(x - est) <= 0.8 and x > T[-1] + 0.4]  # 12-11: 쉼표 쉼에 맞추려고 0.5→0.8
        T.append(min(near, key=lambda x: abs(x - est) - (ends[x] - x) * 2) if near else max(est, T[-1] + 0.4))  # 12-11: 긴 쉼(쉼표)을 숨 쉼보다 먼저
    T.append(E)
    for j, p in enumerate(ph):
        events.append((T[j], T[j + 1], p, i))


# 12-11: Whisper 낱말 시각이 있으면 그것으로 덩어리 경계를 다시 맞춤(쉼만으로는 0.5~1초 어긋남). 못 쓰면 위 쉼 방식 그대로.
try:
    import whisper_align as wa
    spans = [(ci['start'], ci['start'] + ci['dur'], c.get('phrases') or [x.strip() for x in c['subtitle'].split('/')])
             for c, ci in zip(plan['cuts'], cuts)]
    W_STARTS, W_NOTES = wa.align(voice, spans)
    events = []
    for i, ((S, E, ph), T) in enumerate(zip(spans, W_STARTS), 1):
        T = T + [E]
        for j, p in enumerate(ph):
            events.append((T[j], T[j + 1], p, i))
    print('자막 시간: Whisper 낱말 시각으로 맞춤')
    for i, (S, E, ph) in enumerate(spans, 1):  # 끝 잘림: 컷 끝 바로 앞까지 말소리가 이어지면(쉼이 없으면) 잘린 것
        if i < len(spans) and not any(s0 <= E - 0.12 and e0 >= E - 0.03 for s0, e0 in zip(st, en)):
            W_NOTES.append(f'컷 {i}: 끝 잘림 의심(컷 끝 {E:.2f}초 직전까지 말소리)')
    for n_ in W_NOTES:
        print('  알림:', n_)
except Exception as ex:  # noqa: BLE001 — 받아쓰기 실패는 쉼 방식으로 계속
    print(f'자막 시간: Whisper 못 씀({type(ex).__name__}: {str(ex)[:120]}) → 쉼 방식')



def fit(p):  # 한 줄 지키기: Black 80 에 여백 30 이면 "진짜 세상이 있다고 했죠"(11.9em)까지 한 줄(12-11 실측). 더 길면 그 덩어리만 글자 줄임
    em = sum(1 if '가' <= ch <= '힣' else 0.6 if ch.isalnum() else 0.3 for ch in p)
    lim = 11.9 * 80 / a.size
    return '' if em <= lim else '{\\fs%d}' % int(a.size * lim / em)


def ts(t):
    cs = int(round(t * 100)); h, cs = divmod(cs, 360000); mi, cs = divmod(cs, 6000); s, cs = divmod(cs, 100)
    return f'{h}:{mi:02d}:{s:02d}.{cs:02d}'


W, H = 720, 1280
mv = int(H * (1 - a.center) - a.size * 0.6)
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,{a.font},{a.size},&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,-1,0,0,0,100,100,0,0,1,{a.outline},0,2,30,30,{mv},1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + ''.join(f'Dialogue: 0,{ts(s)},{ts(e)},Sub,,0,0,0,,{fit(p)}{p}\n' for s, e, p, _ in events)
work = mp4.parent
af = work / f"{mp4.stem}_sub.ass"
af.write_text(ass, encoding='utf-8-sig')
vf = f"subtitles={af.name}"
if a.fontsdir:  # 경로의 드라이브 콜론을 필터에 넣지 않으려고 작업 폴더 안 _fonts 로 복사
    import shutil
    fd = work / '_fonts'; fd.mkdir(exist_ok=True)
    for f in Path(a.fontsdir).glob('*.tt[fc]'):
        shutil.copy2(f, fd / f.name)
    vf += ':fontsdir=_fonts'
if a.cover_old:
    y0 = int(H * 0.64)
    vf = f"split[a][b];[b]crop={W}:{int(H * 0.17)}:0:{y0},boxblur=30:3[c];[a][c]overlay=0:{y0},{vf}"
out = work / f"{mp4.stem}_sub.mp4"; outb = work / f"{mp4.stem}_sub_bgm_only.mp4"
run = lambda args: subprocess.run(['ffmpeg', '-v', 'error', '-y'] + args, cwd=work, check=True)
# 12-10 참고 쇼츠 맞춤: 음량을 고르게(쇼츠 흔한 처리). 목소리판·BGM판 모두.
AF = [] if a.no_loudnorm else ['-af', 'loudnorm=I=-14:LRA=3:TP=-1.5', '-ar', '48000']
run(['-i', mp4.name, '-vf', vf, '-c:v', 'libx264', '-crf', '18', '-preset', 'medium', '-pix_fmt', 'yuv420p'] + AF + ['-c:a', 'aac', '-b:a', '192k', out.name])
if a.bgm_only and bgm.exists():
    run(['-i', out.name, '-i', str(bgm), '-map', '0:v', '-map', '1:a', '-c:v', 'copy'] + AF + ['-c:a', 'aac', '-b:a', '192k', '-shortest', outb.name])
for s, e, p, i in events:
    print(f'  컷 {i}  {s:6.2f}~{e:6.2f}초  {p}')
print('→', out.relative_to(KIT).as_posix(), '/', outb.relative_to(KIT).as_posix() if a.bgm_only and bgm.exists() else '(대사 삭제본 안 만듦)')
