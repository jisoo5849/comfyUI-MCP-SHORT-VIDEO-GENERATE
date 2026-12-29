import json, shutil, os, glob
j=json.load(open('final_log.json',encoding='utf-8'))
for s in ('56','59'):
    out=j[s]['out']; print(s, out)
    shutil.copy2(f'after/{s}.mp4', out); print(' size', os.path.getsize(out))
root=os.path.dirname(j['56']['out'])
wk=os.path.join(root,'_작업자료')
for f in glob.glob('chosen/sf67_s56_k*.png')+glob.glob('chosen/sf67_s59_k*.png'):
    shutil.copy2(f, os.path.join(wk,'scene_images',os.path.basename(f)))
for f in ('specs3.py','final_log.json','picks.json','vjobs.json','post.py','shake.py','rerender.py','vwait.py'):
    shutil.copy2(f, os.path.join(wk,'scripts',f))
md=os.path.join(wk,'진행상황.md')
t=open(md,encoding='utf-8').read()
for line in t.splitlines():
    if '56' in line[:8] or '59' in line[:8] or '62' in line[:8] or '63' in line[:8] or '완성' in line[:40]: print('MD:',line)
print(sorted(os.listdir(root)))
