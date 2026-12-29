#!/bin/bash
# 고친 편의 목소리 길이만 다시 재고 문턱만 본다(생성은 안 함). 체인이 다른 편 생성 중일 때 끼워 돌림.
#   bash runs/measure_k.sh 2 [5 ...]
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
for n in "$@"; do
  id=$(printf "k%02d" "$n")
  $PY -X utf8 cutlist_driver.py --ids "$n" --prefix k --plans-dir "$K/output/plans_k15_en" --no-llm > "runs/cutlist_$id.remeasure.log" 2>&1
  $PY -X utf8 kids15/gate_k.py "$id"; echo "$id 다시 잰 결과 코드 $? $(date +%T)"
done
