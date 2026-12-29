#!/bin/bash
# 첫 바퀴 체인이 끝나면(체인 끝), kids15j/redo_ids.txt 에 적힌 편(길이 넘어 줄인 편)을 다시 잰 뒤 생성.
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
until grep -q '체인 끝' runs/chain_j15.log; do sleep 30; done
ids=$(cat kids15j/redo_ids.txt)
echo "=== 다시 하는 편: $ids $(date +%T) ===" >> runs/chain_j15.log
bash runs/chain_j15.sh $ids >> runs/chain_j15.log 2>&1
