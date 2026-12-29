"""자막을 그리지 않는 사본(12-10 사용자 지시: 자막을 말 속도에 맞춰 짧게 끊기). 컷 영상(P:348 CreateVideo)의 그림 입력을
자막 합성(P:346) 대신 자막 없는 화면(P:342)으로 바꾼다. 자막은 개발 PC 에서 output/qw01/tools/burn_subs.py 가 구간별로 굽는다.
사용: python -I make_nosub_copy.py <원본 사본> <새 사본>
"""
import json, sys
if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    d = json.load(open(src, encoding='utf-8'))
    n = 0
    for k, v in d.items():
        if v['class_type'] == 'CreateVideo' and k.endswith(':348'):
            P = k.rsplit(':', 1)[0]
            assert v['inputs']['images'] == [f'{P}:346', 0], (k, v['inputs']['images'])
            assert d[f'{P}:342']['class_type'] == 'ImageScale'
            v['inputs']['images'] = [f'{P}:342', 0]; n += 1
    assert n == 24, n
    # 12-10 17:1x 사용자 결정(참고 쇼츠 맞춤): 배경음을 목소리에 더 가깝게(-16 → -12dB). 컷 여유(노드 15)는 키트 규칙 '0.5 이상'이라 그대로.
    assert d['60']['class_type'] == 'AudioAdjustVolume'
    d['60']['inputs']['volume'] = -12; d['60']['_meta']['title'] = '배경음 -12dB(qw01)'
    json.dump(d, open(dst, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('자막 없는 컷 영상', n, '→', dst)
