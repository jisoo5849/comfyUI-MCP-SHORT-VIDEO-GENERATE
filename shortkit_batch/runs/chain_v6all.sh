#!/bin/bash
# 12-21 사용자: "팀원전달_대본v6에 있는 대본 … 그 폴더에 있는 대본으로 숏폼 제작해줘 처음부터 끝까지".
# EP.01~30(13 은 er13 으로 이미 만듦) 순서대로 redo/run_one.sh: 길이 재기 → 목소리 고르기 → 자막 없는 경량판 → 팀원 자막 → 끝 Elixir 2초.
# 앞 편 생성(make) 중에 다음 편 준비(prep)를 돌린다(둘은 상태 파일이 달라 같이 돌아도 됨, 같은 단계 두 편은 동시에 안 돌림).
# 기획 키트 output/plans_v6all/e6vNN.json(v6all/make_v6_plans.py), 사이클 = 편 번호 + 900, 화면 실행기는 앞글자 'e'.
# 멈춤: runs/chain_v6all.stop 이 있으면 새 편을 시작하지 않음. 돌고 있는 이 파일은 고치지 말 것.
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT="C:/Users/shj04/Downloads/숏폼/StatUpAI_대본v6_30편_20261221"
mkdir -p "$OUT"
PREV=""
for n in $($PY -X utf8 -c "import json;print(' '.join(map(str, json.load(open('v6all/order.json')))))"); do
  [ -f runs/chain_v6all.stop ] && { echo "멈춤 표시 발견 $(date +%T)"; break; }
  SID=$(printf "e6v%02d" "$n")
  [ -f "runs/$SID.json" ] && { echo "$SID 이미 생성 기록 있음 → 건너뜀"; continue; }
  bash redo/run_one.sh e6v "$n" "$K/output/plans_v6all" "$OUT" 900 1 prep > "runs/v6all_$SID.log" 2>&1
  grep -q "준비 끝" "runs/v6all_$SID.log" || { echo "$SID 준비 실패 → 다음 편"; tail -3 "runs/v6all_$SID.log"; continue; }
  echo "$SID 준비 끝 $(date +%T)"
  [ -n "$PREV" ] && wait "$PREV"
  bash redo/run_one.sh e6v "$n" "$K/output/plans_v6all" "$OUT" 900 1 make >> "runs/v6all_$SID.log" 2>&1 &
  PREV=$!
done
[ -n "$PREV" ] && wait "$PREV"
echo "전부 끝 $(date +%T)"
