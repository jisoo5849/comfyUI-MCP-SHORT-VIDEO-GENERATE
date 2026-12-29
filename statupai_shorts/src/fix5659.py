import json
p='final_log.json'; j=json.load(open(p,encoding='utf-8'))
print({k:j[k].get('still') for k in ('62','56','59')}, list(j['62'].keys()))
j['56']['still']=['1','3','4','5']; j['56']['manual']=True; j['56']['note']='k4 LTX: check vanished, bars fell -> still'
j['59']['still']=['1','3','4']; j['59']['manual']=True; j['59']['note']='k4 LTX: y-axis broke -> still'
json.dump(j,open(p,'w',encoding='utf-8'),ensure_ascii=False,indent=1)
