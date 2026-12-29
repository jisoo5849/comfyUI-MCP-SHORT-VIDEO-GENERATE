#!/bin/bash
# 12-20 사용자 "2번 아인슈타인의 논쟁 다시 재생성" → v14(부엉이·곰도 실존 인물도 없이 의미를 담은 장면(초상권), 자막은 v02 그대로).
# 10~12편 줄(runs/chain_user9c.log)이 끝난 뒤 같은 방식(경량판)으로 시작하고, 끝나면 파일 이름을 02_…_다시 으로 바꾼다.
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
echo "v14 대기 시작 $(date +%T) — 10~12편이 끝나면 시작"
until grep -q "전부 끝" runs/chain_user9c.log 2>/dev/null; do sleep 60; done
OUT="C:/Users/shj04/Downloads/숏폼/사용자원문_2편_다시_20261220"
IDS="14" OUT="$OUT" bash runs/chain_user9.sh
f="$OUT/14_아인슈타인의_논쟁.mp4"
if [ -f "$f" ]; then
  mv "$f" "$OUT/02_아인슈타인의_논쟁_다시.mp4" && echo "이름 바꿈 → 02_아인슈타인의_논쟁_다시.mp4"
else
  echo "완성 파일 없음: $f"
fi
