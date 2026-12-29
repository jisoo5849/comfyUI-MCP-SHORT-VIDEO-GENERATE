#!/bin/bash
# 12-17 어린이 양자 숏폼 15편(k01~k15).
# 편마다: 준비 표시(kids15/ready/kNN.ok, check_k.py --mark) 기다림 → 컷 목록(목소리 실측) → 문턱(gate_k.py: 완성 40~50초·스토리 2/3)
#        → 원래 판 생성(화면 실행기 PREFIX 'k') → 끝 카드 2초 → 새 폴더.
# 사용자 12-17 "경량판 사용하지마" → shorts_kit_api_hub.json(장면 그림 Qwen 50스텝·CFG 4, 영상 Wan 4스텝). 경량판과 다른 곳은 그림 스위치 24개뿐.
#   bash runs/chain_k15.sh            # 1~15 차례로
#   bash runs/chain_k15.sh 3 7        # 고친 편만 다시
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT="C:/Users/shj04/Downloads/StatUpAi_어린이양자숏폼_15편_20261217"
IDS="$*"
[ -z "$IDS" ] && IDS="1 2 3 4 5 6 7 8 9 10 11 12 13 14 15"
for n in $IDS; do
  id=$(printf "k%02d" "$n")
  while [ ! -f "kids15/ready/$id.ok" ]; do sleep 30; done
  echo "$id 준비됨 $(date +%T)"
  $PY -X utf8 cutlist_driver.py --ids "$n" --prefix k --plans-dir "$K/output/plans_k15_en" --no-llm > "runs/cutlist_$id.log" 2>&1
  if ! $PY -X utf8 kids15/gate_k.py "$id"; then
    echo "$id 문턱 못 넘음 → 생성 안 함 $(date +%T)"
    continue
  fi
  echo "$id 생성 시작 $(date +%T)"
  $PY -X utf8 gen_driver.py --ids "$n" --prefix k --plans-dir "$K/output/plans_k15" --deliver "$OUT" --cycle-offset 300 \
      --workflow "$K/workflows/shorts_kit_api_hub.json" > "runs/gen_$id.log" 2>&1
  echo "$id 생성 끝 $(date +%T): $(grep -h '마무리 종료' "runs/gen_$id.log" | cut -c1-170)"
done
echo "체인 끝 $(date +%T)"
