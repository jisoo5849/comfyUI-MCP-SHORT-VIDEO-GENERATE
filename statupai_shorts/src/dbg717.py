import subprocess, sys, imageio_ffmpeg as I
PY = sys.executable
for st, name in (("1,2,3,4,5", "a"), ("6", "b"), ("1,2,3,4,5,6", "c")):
    subprocess.run([PY, "-X", "utf8", "post.py", "56", "test30/s56_fake30.mp4", f"test30/dbg_{name}.mp4", "--still", st], capture_output=True)
    print(st, I.count_frames_and_secs(f"test30/dbg_{name}.mp4"))
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
def vhash(p):
    return subprocess.run([FF, "-v", "error", "-i", p, "-map", "0:v", "-f", "md5", "-"], capture_output=True, text=True).stdout.strip()
import json
log = json.load(open("final_log.json", encoding="utf-8"))
for sid in ("56", "62"):
    subprocess.run([PY, "-X", "utf8", "post.py", sid, f"vids/s{sid}_story.mp4", f"test30/old_{sid}.mp4", "--still", ",".join(log[sid]["still"])], capture_output=True)
    print("old 25 s", sid, I.count_frames_and_secs(f"test30/old_{sid}.mp4"), "same as delivered:", vhash(f"test30/old_{sid}.mp4") == vhash(f"after/{sid}.mp4"))
