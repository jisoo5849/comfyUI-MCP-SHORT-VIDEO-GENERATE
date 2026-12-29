import json, os, re
j = json.load(open("final_log.json", encoding="utf-8"))
p = os.path.join(os.path.dirname(j["56"]["out"]), "_작업자료", "기획표_인문학_52-67.html")
t = open(p, encoding="utf-8").read()
print(re.findall(r"<p class='sub'>(.*?)</p>", t)[0])
print(sorted(set(re.findall(r"class='t'>([^<]+)<", t))))
print(re.findall(r"길이 약 25초[^<]*<b>[^<]*</b>[^<]*<b>[^<]*</b>", t))
