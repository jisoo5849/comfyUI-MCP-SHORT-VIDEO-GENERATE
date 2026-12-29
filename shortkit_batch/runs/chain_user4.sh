#!/bin/bash
# 12-14 추가 4편(u04~u07): 컷 목록 → 앞 3편 생성이 끝나면 이어서 경량판 생성
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
$PY -X utf8 cutlist_driver.py --ids 4-7 --prefix u --plans-dir "$K/output/plans_user3_en" --no-llm > runs/cutlist_user4.log 2>&1 || exit 2
echo "컷 목록 끝 $(date +%T), 앞 3편 끝나기 기다림"
until grep -q "^끝\." runs/gen_user3_c.log 2>/dev/null; do sleep 30; done
echo "앞 3편 끝 $(date +%T), 추가 4편 시작"
$PY -X utf8 gen_driver.py --ids 4-7 --prefix u --plans-dir "$K/output/plans_user3" --deliver "C:/Users/shj04/Downloads/숏폼/사용자원문_3편_20261214" --cycle-offset 200 --workflow "$K/workflows/shorts_kit_api_hub_lite.json" > runs/gen_user4.log 2>&1
echo "추가 4편 끝 $(date +%T)"
