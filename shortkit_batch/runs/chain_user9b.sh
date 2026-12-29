#!/bin/bash
# 12-20 추가 3편(Downloads/양자 시뮬레이션.txt → v10~v12): 앞 9편 줄(chain_user9)이 끝난 뒤 같은 방식으로.
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
FIRST="C:/Users/shj04/AppData/Local/Temp/claude/73e46b433c82edd3/4fa306c2-62d5-4c02-8ccd-0601fd41e4ec/tasks/bm5ha9mad.output"
until grep -q "전부 끝" "$FIRST" 2>/dev/null; do sleep 60; done
IDS="10 11 12" bash runs/chain_user9.sh
