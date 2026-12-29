#!/bin/bash
# 12-14: u10(겨뤄서 검증) 컷 목록 → 47.3초 이하 확인 → u02·u04~u07 생성이 끝나면 이어서 경량판 생성
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
$PY -X utf8 cutlist_driver.py --ids 10 --prefix u --plans-dir "$K/output/plans_user3_en" --no-llm > runs/cutlist_user10.log 2>&1 || exit 2
t=$(grep -h '합계' "$K/output/preprod/u10.log" | tail -1 | sed -E 's/.*합계 약 ([0-9.]+)초.*/\1/')
echo "u10 컷 목록 $t초"
awk -v t="$t" 'BEGIN{exit !(t+0 <= 47.3)}' || { echo "47.3초 넘음 → 생성 안 함"; exit 3; }

echo "u10 생성 시작"
$PY -X utf8 gen_driver.py --ids 10 --prefix u --plans-dir "$K/output/plans_user3" --deliver "C:/Users/shj04/Downloads/숏폼/사용자원문_3편_20261214" --cycle-offset 200 --workflow "$K/workflows/shorts_kit_api_hub_lite.json" > runs/gen_user10.log 2>&1
echo "u10 생성 끝 $(date +%T)"
