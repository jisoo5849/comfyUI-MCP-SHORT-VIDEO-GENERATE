#!/bin/bash
# 12-21 사용자 "고쳐서 다시 만들기" → v14(2편 아인슈타인의 논쟁, 의미 장면판) 불량 컷을 고쳐 경량판으로 다시 생성.
#  고친 컷: 8·21 움직임만(첫 그림은 멀쩡), 9·15 장면+움직임. 12-20 판 기록·계획은 runs/v14_1220_backup/ 에 보관.
#  사이클 번호는 614(오프셋 600) → 12-20 판 기록(514)을 덮지 않는다.
#  완성되면 02_아인슈타인의_논쟁_수정.mp4 로 이름을 바꾼다(12-20 판 02_…_다시.mp4 는 그대로 둔다).
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
OUT="C:/Users/shj04/Downloads/숏폼/사용자원문_2편_다시_20261220"
id=v14
[ -f "user9/ready/$id.ok" ] || { echo "검사 통과 표시 없음: user9/ready/$id.ok → 멈춤"; exit 1; }
[ -f "runs/$id.json" ] && { echo "runs/$id.json 이 남아 있어 생성이 건너뛰어짐 → 멈춤"; exit 1; }
mark="runs/.${id}_rerun_start"; touch "$mark"
echo "$id 수정판 길이 재기 시작 $(date +%T)"
$PY -X utf8 cutlist_driver.py --ids 14 --prefix v --plans-dir "$K/output/plans_user9_en" --no-llm > "runs/cutlist_$id.log" 2>&1
rc=$?
if [ $rc -ne 0 ] || [ ! "$K/output/preprod/$id/cutlist.txt" -nt "$mark" ]; then
  echo "길이 재기 실패(종료 코드 $rc, 새 컷 목록 없음) → 멈춤"; exit 1
fi
echo "$id 길이: $(grep -h '합계' "$K/output/preprod/$id.log" 2>/dev/null | tail -1)"
$PY -X utf8 gen_driver.py --ids 14 --prefix v --plans-dir "$K/output/plans_user9" --deliver "$OUT" --cycle-offset 600 \
    --workflow "$K/workflows/shorts_kit_api_hub_lite.json" > "runs/gen_$id.log" 2>&1
echo "$id 생성 끝 $(date +%T): $(grep -h '마무리 종료' "runs/gen_$id.log" | cut -c1-170)"
f="$OUT/14_아인슈타인의_논쟁.mp4"
if [ -f "$f" ]; then
  mv "$f" "$OUT/02_아인슈타인의_논쟁_수정.mp4" && echo "이름 바꿈 → 02_아인슈타인의_논쟁_수정.mp4"
else
  echo "완성 파일 없음: $f"
fi
echo "전부 끝 $(date +%T)"
