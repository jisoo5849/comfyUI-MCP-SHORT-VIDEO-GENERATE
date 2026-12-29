import json, subprocess
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
h = lambda p: subprocess.run([FF, "-v", "error", "-i", p, "-map", "0:v", "-f", "md5", "-"], capture_output=True, text=True).stdout.strip()
out = json.load(open("final_log.json", encoding="utf-8"))["01"]["out"]
print("picture same as delivered:", h("after/01.mp4") == h(out))
