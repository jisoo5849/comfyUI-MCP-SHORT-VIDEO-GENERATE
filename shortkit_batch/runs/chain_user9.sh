#!/bin/bash
# 12-20 사용자 원문 9편(Downloads/슈뢰딩거의 고양이.txt): 자막 글자 그대로, 클레이 2편(v01·v08) + 다른 화풍 7편, 경량판.
# 사용자 "생각하지 말고 생성해" → 길이 문턱 없음. 장면이 준비된(user9/ready/vNN.ok) 편부터 길이 재기 → 생성 → 끝 카드·전달.
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT="${OUT:-C:/Users/shj04/Downloads/숏폼/사용자원문_9편_20261220}"
left=" ${IDS:-1 2 3 4 5 6 7 8 9} "
while [ -n "$(echo $left)" ]; do
  pick=""
  for n in $left; do [ -f "user9/ready/$(printf v%02d $n).ok" ] && { pick=$n; break; }; done
  if [ -z "$pick" ]; then sleep 30; continue; fi
  left="${left/ $pick / }"
  id=$(printf "v%02d" "$pick")
  echo "$id 길이 재기 시작 $(date +%T)"
  $PY -X utf8 cutlist_driver.py --ids "$pick" --prefix v --plans-dir "$K/output/plans_user9_en" --no-llm > "runs/cutlist_$id.log" 2>&1
  echo "$id 길이: $(grep -h '합계' "$K/output/preprod/$id.log" 2>/dev/null | tail -1)"
  $PY -X utf8 gen_driver.py --ids "$pick" --prefix v --plans-dir "$K/output/plans_user9" --deliver "$OUT" --cycle-offset 500 \
      --workflow "$K/workflows/shorts_kit_api_hub_lite.json" > "runs/gen_$id.log" 2>&1
  echo "$id 생성 끝 $(date +%T): $(grep -h '마무리 종료' "runs/gen_$id.log" | cut -c1-170)"
done
echo "전부 끝 $(date +%T)"
