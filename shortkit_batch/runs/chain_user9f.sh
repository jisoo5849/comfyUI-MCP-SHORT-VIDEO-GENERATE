#!/bin/bash
# 12-21 2차: 1차 수정판(02_…_수정.mp4) 점검에서 8컷 탁자 갈라짐·9컷 컵 붓기가 새로 생겨 8·9컷만 다시 고쳐 생성.
#  고친 컷: 8 움직임만(빛만), 9 장면+움직임(컵 → 유리구 속 흔들리는 화살표). 1차 수정판 기록·계획은 runs/v14_1221a_backup/ 에 보관.
#  사이클 번호는 714(오프셋 700) → 앞 기록(514·614)을 덮지 않는다.
#  완성되면 02_아인슈타인의_논쟁_수정2.mp4 로 이름을 바꾼다(앞의 02_…_다시.mp4·02_…_수정.mp4 는 그대로 둔다).
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT="C:/Users/shj04/Downloads/숏폼/사용자원문_2편_다시_20261220"
id=v14
[ -f "user9/ready/$id.ok" ] || { echo "검사 통과 표시 없음: user9/ready/$id.ok → 멈춤"; exit 1; }
[ -f "runs/$id.json" ] && { echo "runs/$id.json 이 남아 있어 생성이 건너뛰어짐 → 멈춤"; exit 1; }
mark="runs/.${id}_rerun_start"; touch "$mark"
echo "$id 수정2 길이 재기 시작 $(date +%T)"
$PY -X utf8 cutlist_driver.py --ids 14 --prefix v --plans-dir "$K/output/plans_user9_en" --no-llm > "runs/cutlist_$id.log" 2>&1
rc=$?
if [ $rc -ne 0 ] || [ ! "$K/output/preprod/$id/cutlist.txt" -nt "$mark" ]; then
  echo "길이 재기 실패(종료 코드 $rc, 새 컷 목록 없음) → 멈춤"; exit 1
fi
echo "$id 길이: $(grep -h '합계' "$K/output/preprod/$id.log" 2>/dev/null | tail -1)"
$PY -X utf8 gen_driver.py --ids 14 --prefix v --plans-dir "$K/output/plans_user9" --deliver "$OUT" --cycle-offset 700 \
    --workflow "$K/workflows/shorts_kit_api_hub_lite.json" > "runs/gen_$id.log" 2>&1
echo "$id 생성 끝 $(date +%T): $(grep -h '마무리 종료' "runs/gen_$id.log" | cut -c1-170)"
f="$OUT/14_아인슈타인의_논쟁.mp4"
if [ -f "$f" ]; then
  mv "$f" "$OUT/02_아인슈타인의_논쟁_수정2.mp4" && echo "이름 바꿈 → 02_아인슈타인의_논쟁_수정2.mp4"
else
  echo "완성 파일 없음: $f"
fi
echo "전부 끝 $(date +%T)"
