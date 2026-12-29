import json, subprocess, sys
j = json.load(open("final_log.json", encoding="utf-8"))
print({k: v["still"] for k, v in j.items()})
j["01"]["still"] = ["1", "2", "3", "4", "5"]; j["01"]["manual"] = True
j["01"]["note"] = "30 s layout. LTX changed all 5: k1 garbled WEEKS + extra clocks, k2 top arrow gone, k3 accuracy bars collapsed, k4 step arrows gone, k5 report shrank + stray line -> stills; ending card k6 LTX"
json.dump(j, open("final_log.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
r = subprocess.run([sys.executable, "-X", "utf8", "rerender.py", "post.py", "after", "01"], capture_output=True, text=True); print(r.stdout.strip()[-200:], r.stderr[-300:])
import shake, imageio_ffmpeg as I
print("frames", I.count_frames_and_secs("after/01.mp4"))
print([(s["scene"], s["shake"], s["move"]) for s in shake.measure("after/01.mp4")], shake.FR)
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
fr = [80, 220, 350, 480, 620, 690, 694, 698, 705, 717]
sel = "+".join(f"eq(n\,{f})" for f in fr)
subprocess.run([FF, "-y", "-v", "error", "-i", "after/01.mp4", "-vf", f"select='{sel}',scale=288:512,tile=5x2", "-frames:v", "1", "-fps_mode", "vfr", "fs_01.png"], check=True)
