#!/bin/bash
# 12-18 어린이 양자 숏폼 쉬운설명판 15편(j01~j15). 사용자 12-18: 추상적 → 직관적 설명·큐비트 진짜 이름, "경량화 사용해줘".
# 편마다: 준비 표시(kids15j/ready/jNN.ok, check_j.py --mark) 기다림 → 컷 목록(목소리 실측) → 문턱(gate_j.py: 완성 40~50초·스토리 2/3)
#        → 경량판 생성(shorts_kit_api_hub_lite.json, 화면 실행기 page_runner_j15.js PREFIX 'j') → 끝 카드 2초 → 새 폴더.
#   bash runs/chain_j15.sh            # 1~15 차례로
#   bash runs/chain_j15.sh 3 7        # 고친 편만 다시
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT="C:/Users/shj04/Downloads/StatUpAi_어린이양자숏폼_쉬운설명판_15편_20261218"
IDS="$*"
[ -z "$IDS" ] && IDS="1 2 3 4 5 6 7 8 9 10 11 12 13 14 15"
for n in $IDS; do
  id=$(printf "j%02d" "$n")
  while [ ! -f "kids15j/ready/$id.ok" ]; do sleep 30; done
  echo "$id 준비됨 $(date +%T)"
  $PY -X utf8 cutlist_driver.py --ids "$n" --prefix j --plans-dir "$K/output/plans_j15_en" --no-llm > "runs/cutlist_$id.log" 2>&1
  if ! $PY -X utf8 kids15j/gate_j.py "$id"; then
    echo "$id 문턱 못 넘음 → 생성 안 함 $(date +%T)"
    continue
  fi
  echo "$id 생성 시작 $(date +%T)"
  $PY -X utf8 gen_driver.py --ids "$n" --prefix j --plans-dir "$K/output/plans_j15" --deliver "$OUT" --cycle-offset 400 \
      --workflow "$K/workflows/shorts_kit_api_hub_lite.json" > "runs/gen_$id.log" 2>&1
  echo "$id 생성 끝 $(date +%T): $(grep -h '마무리 종료' "runs/gen_$id.log" | cut -c1-170)"
done
echo "체인 끝 $(date +%T)"
