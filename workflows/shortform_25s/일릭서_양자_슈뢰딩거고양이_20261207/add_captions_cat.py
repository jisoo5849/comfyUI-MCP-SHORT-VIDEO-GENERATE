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
    (0.3, 4.55, "닫힌 상자 속 고양이와 방사성 원자,", "원자가 붕괴하면 독이 퍼지는 장치"),
    (4.85, 8.6, "관측하기 전의 원자는 붕괴한 상태와", "붕괴하지 않은 상태가 겹친 '중첩' 상태"),
    (8.9, 12.65, "그렇다면 상자 속 고양이도", "살아 있으면서 동시에 죽어 있을까요?"),
    (12.95, 16.7, "상자를 열어 관측하는 순간", "중첩은 무너지고 하나의 결과로 정해집니다"),
    (17.0, 21.7, "양자컴퓨터의 큐비트도 0과 1의 중첩으로", "계산하고, 간섭으로 정답 확률을 키웁니다"),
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
