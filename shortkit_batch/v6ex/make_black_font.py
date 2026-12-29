"""Noto Sans KR 가변 글꼴(C:/Windows/Fonts/NotoSansKR-VF.ttf)에서 Black(굵기 900)만 고정 글꼴로 뽑는다.
까닭: libass(DirectWrite)가 가변 글꼴의 'Noto Sans KR Black' 을 못 찾아 맑은 고딕 굵게로 바뀜(12-21 시험). 팀원 문서 글꼴을 지키려고
고정 글꼴 파일을 만들어 subtitles 필터의 fontsdir 로 준다. 이름은 가족 'Noto Sans KR Black' 으로 맞춘다.
"""
import sys
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
src, dst = sys.argv[1], sys.argv[2]
f = TTFont(src)
inst = instantiateVariableFont(f, {"wght": 900}, updateFontNames=False)
name = inst["name"]
fam, full, ps = "Noto Sans KR Black", "Noto Sans KR Black", "NotoSansKR-Black"
for rec in list(name.names):
    if rec.nameID in (1, 4, 6, 16, 17, 3):
        name.removeNames(nameID=rec.nameID)
for pid, eid, lid in ((3, 1, 0x409), (1, 0, 0)):
    name.setName(fam, 1, pid, eid, lid); name.setName("Regular", 2, pid, eid, lid)
    name.setName(full, 4, pid, eid, lid); name.setName(ps, 6, pid, eid, lid); name.setName("NotoSansKR-Black-static", 3, pid, eid, lid)
inst["OS/2"].usWeightClass = 900
inst.save(dst)
print("저장", dst)
