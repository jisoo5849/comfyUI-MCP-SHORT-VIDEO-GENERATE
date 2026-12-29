#!/bin/bash
# 12-20 StatUpAI 홍보 대본(scripts_metadata.csv) EP.01 → v13, 사용자 "1번만 먼저": 지금 생성 중인 편 다음 차례로.
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT="C:/Users/shj04/Downloads/숏폼/StatUpAI_홍보_EP01_20261220"
mkdir -p "$OUT"
$PY -X utf8 cutlist_driver.py --ids 13 --prefix v --plans-dir "$K/output/plans_user9_en" --no-llm > runs/cutlist_v13.log 2>&1
echo "v13 길이: $(grep -h '합계' "$K/output/preprod/v13.log" 2>/dev/null | tail -1)"
$PY -X utf8 gen_driver.py --ids 13 --prefix v --plans-dir "$K/output/plans_user9" --deliver "$OUT" --cycle-offset 500 \
    --workflow "$K/workflows/shorts_kit_api_hub_lite.json" > runs/gen_v13.log 2>&1
echo "v13 생성 끝 $(date +%T): $(grep -h '마무리 종료' runs/gen_v13.log | cut -c1-200)"
