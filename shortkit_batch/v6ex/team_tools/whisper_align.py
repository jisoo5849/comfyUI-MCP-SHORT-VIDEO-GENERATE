"""목소리 파일을 Whisper 로 받아써 자막 덩어리(phrases)마다 실제로 말하기 시작한 시각을 찾는다(개발 PC CPU, GPU 안 씀). qw01 전용.
12-11 사용자 승인(faster-whisper + medium). 쉼(silencedetect)만으로는 목소리가 쉼표와 다르게 쉬어 경계가 0.5~1초 어긋났음(R05).
- 방법: 대본(읽는 표기로 바꾼 것)과 받아쓴 글을 글자 단위로 맞대어(difflib), 덩어리 첫 글자에 맞는 받아쓴 낱말의 시작 시각을 쓴다.
  못 맞춘 덩어리는 앞뒤 맞춘 시각 사이를 글자 수로 나눈다. 받아쓴 결과는 <목소리>.words.json 으로 남겨 다시 쓸 때 재사용.
- 점검: 대본과 다르게 들린 말(한글 덩어리)은 '다르게 들림'으로 알린다. 끝 잘림은 burn_subs 가 쉼으로 본다(Whisper 낱말 끝 시각은 다음 낱말까지 늘어나 못 믿음).
"""
import difflib, json, re, subprocess
from pathlib import Path

KIT = Path(__file__).resolve().parents[3]
_MODEL = None


def _rules():
    try:
        return json.loads((KIT / 'rules' / 'pronunciation.json').read_text(encoding='utf-8')).get('rules', [])
    except (OSError, ValueError):
        return []


def read_form(s):  # 키트 '읽기 고침'과 같은 규칙(StatUpAI·SCI·0과 1)
    for r in _rules():
        s = re.sub(r['pattern'], r['replace'], s, flags=re.I if r.get('case_insensitive', True) else 0)
    return s


def _key(s):
    return re.sub(r'[^0-9a-z가-힣]', '', s.lower())


def words(voice: Path, refresh=False):
    cache = voice.with_name(voice.name + '.words.json')
    if cache.exists() and not refresh:
        return json.loads(cache.read_text(encoding='utf-8'))
    global _MODEL
    import numpy as np
    from faster_whisper import WhisperModel
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(voice), '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout   # av.open 버전 문제를 피해 ffmpeg 로 풂
    audio = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    if _MODEL is None:
        _MODEL = WhisperModel('medium', device='cpu', compute_type='int8')
    segs, _ = _MODEL.transcribe(audio, language='ko', word_timestamps=True, vad_filter=False, beam_size=5)
    out = [{'w': w.word.strip(), 's': round(w.start, 3), 'e': round(w.end, 3)} for s in segs for w in s.words]
    cache.write_text(json.dumps(out, ensure_ascii=False, indent=0), encoding='utf-8')
    return out


def align(voice: Path, cuts):
    """cuts: [(start, end, [phrase, ...]), ...] → (덩어리 시작 시각 목록(컷마다), 알림 목록)."""
    ws = words(voice)
    hyp, hyp_t = [], []
    for w in ws:
        k = _key(w['w']); n = max(len(k), 1)
        for j, ch in enumerate(k):
            hyp.append(ch); hyp_t.append((w['s'] + (w['e'] - w['s']) * j / n, w['e']))
    ref, owner = [], []   # owner: (컷, 덩어리, 덩어리 안 글자 번호, 덩어리 길이)
    for ci, (_, _, ph) in enumerate(cuts):
        for pi, p in enumerate(ph):
            k = _key(read_form(p))
            for j, ch in enumerate(k):
                ref.append(ch); owner.append((ci, pi, j, len(k)))
    sm = difflib.SequenceMatcher(None, ref, hyp, autojunk=False)
    hit = {}
    for a, b, size in sm.get_matching_blocks():
        for d in range(size):
            hit[a + d] = b + d
    notes, starts = [], []
    for ci, (S, E, ph) in enumerate(cuts):
        idx = [r for r, o in enumerate(owner) if o[0] == ci]
        T = []
        for pi in range(len(ph)):
            pos = [r for r in idx if owner[r][1] == pi]
            t = None
            for r in pos[:3]:   # 덩어리 앞 세 글자 안에서 맞춘 첫 글자
                if r in hit:
                    t = hyp_t[hit[r]][0] - (owner[r][2] * 0.12); break
            T.append(t)
            miss = [r for r in pos if r not in hit]
            if pi == len(ph) - 1 and len(miss) >= max(2, len(pos) * 0.6) and not re.search('[A-Za-z0-9]', ph[pi]):
                notes.append(f'컷 {ci + 1}: 끝 잘림 의심(마지막 덩어리 "{ph[pi]}"가 안 들림)')  # 12-11 R01: 쉼표 쉼에서 잘려 쉼 점검으로 못 잡음
            elif len(miss) >= max(2, len(pos) // 2) and not re.search('[A-Za-z0-9]', ph[pi]):  # 영문·숫자는 받아쓰기 표기가 갈려 빼고 봄
                notes.append(f'컷 {ci + 1} "{ph[pi]}": 다르게 들림(대본 글자 {len(pos)}개 중 {len(miss)}개 못 맞춤)')
        T[0] = S
        known = [(k, t) for k, t in enumerate(T) if t is not None]
        for k in range(len(T)):   # 못 맞춘 덩어리: 앞뒤 맞춘 시각 사이를 글자 수로 나눔
            if T[k] is None:
                lo = max(x for x in known if x[0] < k)
                hi = min([x for x in known if x[0] > k], default=(len(T), E - 0.3))
                wl = [len(_key(p)) or 1 for p in ph]
                T[k] = lo[1] + (hi[1] - lo[1]) * sum(wl[lo[0]:k]) / (sum(wl[lo[0]:hi[0]]) or 1)
        for k in range(1, len(T)):   # 순서·최소 0.4초 유지, 컷 밖으로 안 나감
            T[k] = min(max(T[k], T[k - 1] + 0.4, S), E - 0.4)
        starts.append(T)
    return starts, notes
