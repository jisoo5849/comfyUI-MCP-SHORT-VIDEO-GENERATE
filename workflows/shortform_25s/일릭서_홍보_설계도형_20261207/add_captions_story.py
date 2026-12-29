# -*- coding: utf-8 -*-
"""Burn silent Korean captions and an ending 'Elixir' title into a 720x1280 short (audio copied as is).

usage: python add_captions.py <in.mp4> <out.mp4>
"""
import os
import subprocess
import sys

FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
FONT_B = "C\\:/Windows/Fonts/malgunbd.ttf"
FONT_R = "C\\:/Windows/Fonts/malgun.ttf"
src, dst = sys.argv[1], sys.argv[2]
work = os.path.join(os.path.dirname(os.path.abspath(__file__)), "captions_tmp")
os.makedirs(work, exist_ok=True)

# (start, end, line1, line2)
CAPS = [
    (0.3, 3.95, "기존의 고전적 머신러닝 기술에", "양자컴퓨팅 기반 알고리즘을 결합한"),
    (4.1, 9.0, "양자·고전 하이브리드 분석 기술을", "고도화하여 정확도를 향상시켰습니다"),
    (9.15, 13.05, "양자 커널(QSVM)이 고차원 데이터 속", "숨은 패턴까지 정밀하게 구분하고"),
    (13.2, 17.1, "양자 신경망(QNN)과 고전 모델이", "함께 학습해 예측을 더 정확하게"),
    (17.25, 21.8, "데이터 입력부터 진단 예측까지", "분석 전 과정을 3분 안에 자동으로"),
]
END_T = 22.0  # ending title start
FADE = 0.3


def tfile(name, text):
    p = os.path.join(work, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    return p.replace("\\", "/").replace(":", "\\:")


def alpha(s, e):
    return (f"if(lt(t,{s}),0,if(lt(t,{s + FADE}),(t-{s})/{FADE},"
            f"if(lt(t,{e - FADE}),1,if(lt(t,{e}),({e}-t)/{FADE},0))))")


f = []
for i, (s, e, l1, l2) in enumerate(CAPS):
    en = f"between(t,{s},{e})"
    # caption band behind the two lines
    f.append(f"drawbox=x=0:y=ih*0.75:w=iw:h=ih*0.115:color=black@0.45:t=fill:enable='{en}'")
    for j, line in enumerate((l1, l2)):
        y = f"h*0.768+{j}*52"
        f.append(f"drawtext=fontfile='{FONT_B}':textfile='{tfile(f'c{i}_{j}.txt', line)}':fontsize=34:"
                 f"fontcolor=white:alpha='{alpha(s, e)}':borderw=2:bordercolor=black@0.6:"
                 f"x=(w-text_w)/2:y={y}:enable='{en}'")
# ending title
end_a = f"if(lt(t,{END_T}),0,if(lt(t,{END_T + 0.6}),(t-{END_T})/0.6,1))"
f.append(f"drawtext=fontfile='{FONT_B}':textfile='{tfile('end_0.txt', 'Elixir')}':fontsize=132:"
         f"fontcolor=white:alpha='{end_a}':shadowcolor=0x00d5ff@0.55:shadowx=0:shadowy=0:borderw=3:bordercolor=0x00d5ff@0.35:"
         f"x=(w-text_w)/2:y=h*0.36:enable='gte(t,{END_T})'")
f.append(f"drawtext=fontfile='{FONT_R}':textfile='{tfile('end_1.txt', '양자·고전 하이브리드 AI 분석 자동화')}':fontsize=36:"
         f"fontcolor=white:alpha='{end_a}':borderw=2:bordercolor=black@0.5:"
         f"x=(w-text_w)/2:y=h*0.36+170:enable='gte(t,{END_T})'")

vf = ",".join(f)
cmd = [FF, "-hide_banner", "-y", "-i", src, "-vf", vf, "-c:v", "libx264", "-crf", "17", "-preset", "slow",
       "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst]
p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("exit", p.returncode)
if p.returncode:
    print(p.stderr[-3000:])
