import subprocess
FF=r'C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe'
fr=[56,160,258,355,465,585]
sel='+'.join(f'eq(n\,{f})' for f in fr)
for s in ('56','59'):
    subprocess.run([FF,'-y','-v','error','-i',f'after/{s}.mp4','-vf',f"select='{sel}',scale=360:640,tile=6x1",'-frames:v','1','-fps_mode','vfr',f'fs_{s}.png'],check=True)
    print(s,'ok')
