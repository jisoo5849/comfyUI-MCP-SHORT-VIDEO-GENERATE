import os, subprocess, datetime
FF = r"C:\Users\shj04\miniconda3\envs\sec_env\Lib\site-packages\imageio_ffmpeg\binaries\ffmpeg-win-x86_64-v7.1.exe"
d = os.path.join(os.path.expanduser("~"), "Downloads", "숏폼")
for n in ("1.m4v", "2.m4v", "3.m4v"):
    p = os.path.join(d, n)
    st = os.stat(p)
    print("==", n, st.st_size, "modified", datetime.datetime.fromtimestamp(st.st_mtime), "created", datetime.datetime.fromtimestamp(st.st_ctime))
    r = subprocess.run([FF, "-hide_banner", "-i", p], capture_output=True, text=True, encoding="utf-8", errors="replace")
    for line in r.stderr.splitlines():
        if any(k in line for k in ("Duration", "Stream", "encoder", "handler_name", "creation_time", "major_brand", "title", "comment")):
            print("  ", line.strip())
