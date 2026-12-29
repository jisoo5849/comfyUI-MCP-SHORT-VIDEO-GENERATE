#!/bin/bash
# 목소리 길이만 다시 재기(생성 없음): bash runs/measure_j.sh 2 5
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
for n in "$@"; do
  id=$(printf "j%02d" "$n")
  $PY -X utf8 cutlist_driver.py --ids "$n" --prefix j --plans-dir "$K/output/plans_j15_en" --no-llm > "runs/cutlist_$id.measure.log" 2>&1
  $PY -X utf8 kids15j/gate_j.py "$id"; echo "$id 잰 결과 코드 $?"
done
