#!/bin/bash
# 12-21 v2: StatUpAI 보완본 남은 편(ep30/order_v2.json 순서, 23편) — 팀원전달 자막 + 띄어읽기 고른 목소리.
# 사용자 12-21: "앞으로 생성 될 숏폼에도 소리 읽기 어색함 오류가 없도록", "ep.8번은 … 자막 위치만 팀원전달 내용에 맞게".
# 편마다 redo/run_one.sh: 길이 재기 → tts_pick(어색하게 끊지 않는 목소리 고르기) → 자막 없는 경량판 생성(화면 실행기)
#   → 팀원전달 자막 입히기(burn_subs) → 끝 Elixir 2초 카드.
# 기획: 키트 output/plans_ep30_v2/eNN.json (ep30/make_v2_plans.py). EP.13 은 대본 v6 방식 예시 er13 으로 만들어 뺌.
# 결과: 보완본 폴더(앞 편들과 같은 곳), 자막 없는 원본은 그 안 _자막없는_원본. 사이클 번호 = 편 번호 + 800(앞 배치와 같음).
# 멈춤: runs/chain_ep30.stop 이 있으면 다음 편으로 넘어가지 않음(지금 편은 끝까지 감).
# 12-21 사용자 지시("지금 제작중인 영상까지만")로 멈춰 둔 상태. 다시 돌릴 때는 사용자 지시를 받은 뒤:
#   cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch && rm runs/chain_ep30.stop && nohup bash runs/chain_ep30_v2.sh > runs/chain_ep30_v2.log 2>&1 &
#   (화면 실행기 page_runner_e30.js 가 허브 탭에 살아 있어야 함 — 앞글자 'e')
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT="C:/Users/shj04/Downloads/숏폼/StatUpAI_홍보_보완본_EP02-30_20261221"
for id in $($PY -X utf8 -c "import json;print(' '.join(json.load(open('ep30/order_v2.json'))))"); do
  [ -f runs/chain_ep30.stop ] && { echo "멈춤 표시 발견 $(date +%T) → 끝"; exit 0; }
  [ -f "runs/$id.json" ] && { echo "$id 이미 생성 기록 있음 → 건너뜀"; continue; }
  [ -f "ep30/ready/$id.ok" ] || { echo "$id 장면 검사 표시(ep30/ready) 없음 → 건너뜀"; continue; }
  bash redo/run_one.sh e "$((10#${id#e}))" "$K/output/plans_ep30_v2" "$OUT" 800 1 all || echo "$id 실패 → 다음 편"
done
echo "전부 끝 $(date +%T)"
