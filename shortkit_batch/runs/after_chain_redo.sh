#!/bin/bash
# 체인이 끝나면 kids15/redo_ids.txt 의 편(고쳐서 다시 잰 편)을 같은 체인으로 생성. 로그는 runs/chain_k15.log 에 이어 씀.
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
until grep -q "체인 끝" runs/chain_k15.log; do sleep 30; done
ids=$(cat kids15/redo_ids.txt)
echo "다시 하는 편: $ids $(date +%T)" >> runs/chain_k15.log
bash runs/chain_k15.sh $ids >> runs/chain_k15.log 2>&1
