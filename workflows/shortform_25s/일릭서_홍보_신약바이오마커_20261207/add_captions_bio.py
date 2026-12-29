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
    (0.3, 3.9, "유전체·단백질·대사체 등 멀티오믹스", "바이오 데이터를 한 번에 통합 분석하고"),
    (4.2, 8.6, "양자 알고리즘이 복잡한 변수 조합을", "빠르게 탐색해 핵심 지표를 찾아냅니다"),
    (8.9, 12.65, "질병과 연관된 새로운 바이오마커를 발굴해", "국제특허(PCT) 출원·논문 게재까지"),
    (12.95, 16.7, "수많은 화합물 가운데 연구 목적에 맞는", "신약 후보물질을 정밀하게 선별합니다"),
    (17.0, 21.7, "데이터 전처리부터 결과 도출까지 자동화,", "수주 걸리던 분석을 2일 이내로"),
]
END_T = 22.05  # ending title start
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
f.append(f"drawtext=fontfile='{FONT_R}':textfile='{tfile('end_1.txt', '신약개발·바이오마커 발굴 통합 자동화')}':fontsize=33:"
         f"fontcolor=white:alpha='{end_a}':borderw=2:bordercolor=black@0.5:"
         f"x=(w-text_w)/2:y=h*0.36+170:enable='gte(t,{END_T})'")

vf = ",".join(f)
cmd = [FF, "-hide_banner", "-y", "-i", src, "-vf", vf, "-c:v", "libx264", "-crf", "17", "-preset", "slow",
       "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", dst]
p = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
print("exit", p.returncode)
if p.returncode:
    print(p.stderr[-3000:])
