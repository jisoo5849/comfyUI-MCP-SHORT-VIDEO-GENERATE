#!/bin/bash
# 12-21 StatUpAI 홍보 대본 보완본(Downloads/scripts_metadata_내레이션보완.csv) EP.02~EP.30 → 키트 e02~e30, 경량판, 실사풍 3D(EP.01 과 같음).
# 사용자 "대중적인 주제 먼저: 영화 → 유명한 역사·문구 → 실험 → 나머지". 순서는 ep30/order.json.
# 장면 검사를 통과한(ep30/ready/eNN.ok) 편 가운데 순서가 가장 앞선 편부터 길이 재기 → 생성 → 끝 카드·전달.
# 사이클 번호 = 편 번호 + 800(802~830, 앞 기록을 덮지 않음). 멈추려면 runs/chain_ep30.stop 을 만든다(지금 편은 끝까지 감).
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT="C:/Users/shj04/Downloads/숏폼/StatUpAI_홍보_보완본_EP02-30_20261221"
mkdir -p "$OUT"
left=" $($PY -X utf8 -c "import json;print(' '.join(json.load(open('ep30/order.json'))))") "
echo "순서:$left"
while [ -n "$(echo $left)" ]; do
  [ -f runs/chain_ep30.stop ] && { echo "멈춤 표시 발견 $(date +%T) → 끝"; exit 0; }
  pick=""
  for id in $left; do [ -f "ep30/ready/$id.ok" ] && { pick=$id; break; }; done
  if [ -z "$pick" ]; then sleep 30; continue; fi
  left="${left/ $pick / }"
  n=$((10#${pick#e}))
  if [ -f "runs/$pick.json" ]; then echo "$pick 이미 생성 기록 있음 → 건너뜀"; continue; fi
  echo "$pick 길이 재기 시작 $(date +%T)"
  $PY -X utf8 cutlist_driver.py --ids "$n" --prefix e --plans-dir "$K/output/plans_ep30_en" --no-llm > "runs/cutlist_$pick.log" 2>&1
  echo "$pick 길이: $(grep -h '합계' "$K/output/preprod/$pick.log" 2>/dev/null | tail -1)"
  $PY -X utf8 gen_driver.py --ids "$n" --prefix e --plans-dir "$K/output/plans_ep30" --deliver "$OUT" --cycle-offset 800 \
      --workflow "$K/workflows/shorts_kit_api_hub_lite.json" > "runs/gen_$pick.log" 2>&1
  echo "$pick 생성 끝 $(date +%T): $(grep -h '마무리 종료' "runs/gen_$pick.log" | cut -c1-170)"
done
echo "전부 끝 $(date +%T)"
