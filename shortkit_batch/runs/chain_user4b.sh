#!/bin/bash
# 12-14: u02·u05·u07 자막 줄인 뒤 컷 목록 다시 → 모두 47.3초 이하면 u02·u04~u07 경량판 생성
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
$PY -X utf8 cutlist_driver.py --ids 2 --prefix u --plans-dir "$K/output/plans_user3_en" --no-llm > runs/cutlist_user4b.log 2>&1 || exit 2
OK=1
for u in u02 u04 u05 u06 u07; do
  t=$(grep -h '합계' "$K/output/preprod/$u.log" | tail -1 | sed -E 's/.*합계 약 ([0-9.]+)초.*/\1/')
  echo "$u 컷 목록 $t초"
  awk -v t="$t" 'BEGIN{exit !(t+0 <= 47.3)}' || OK=0
done
[ $OK = 1 ] || { echo "47.3초 넘는 편 있음 → 생성 안 함"; exit 3; }
echo "생성 시작 $(date +%T)"
$PY -X utf8 gen_driver.py --ids 2,4-7 --prefix u --plans-dir "$K/output/plans_user3" --deliver "C:/Users/shj04/Downloads/숏폼/사용자원문_3편_20261214" --cycle-offset 200 --workflow "$K/workflows/shorts_kit_api_hub_lite.json" > runs/gen_user4.log 2>&1
echo "생성 끝 $(date +%T)"
grep -E "마무리 종료|준비 실패|^끝" runs/gen_user4.log | sed -E "s/\(\{.*'in_sec': ([0-9.]+), 'out_sec': ([0-9.]+).*\}\)/ 영상 \1초 → 완성 \2초/"
