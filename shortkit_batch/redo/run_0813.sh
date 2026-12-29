#!/bin/bash
# 12-21 사용자: "ep8 은 바로 다시 생성하면 되고 13번 수정해주고" — EP.08(목소리·장면 그대로, 팀원전달 자막) → EP.13(어색한 끊김 고친 목소리).
# er08 생성이 화면 대기열에 올라가면(길이 재기 끝) er13 길이 재기·목소리 고르기를 함께 돌리고, er08 이 다 끝나면 er13 생성.
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
PLANS="$K/output/plans_redo"
DEST="C:/Users/shj04/Downloads/숏폼/StatUpAI_예시_EP08자막_EP13읽기수정_20261221"
bash redo/run_one.sh er 8 "$PLANS" "$DEST" 1000 0 all > runs/redo_er08.log 2>&1 &
P8=$!
until grep -q "화면에서 보냄\|실패\|끝" runs/gen_er08.log 2>/dev/null || ! kill -0 $P8 2>/dev/null; do sleep 15; done
echo "er08 대기열 올라감 $(date +%T) → er13 준비 시작"
bash redo/run_one.sh er 13 "$PLANS" "$DEST" 1000 1 prep > runs/redo_er13.log 2>&1
cat runs/redo_er13.log
wait $P8
cat runs/redo_er08.log
grep -q "준비 끝" runs/redo_er13.log || { echo "er13 준비 실패 → 끝"; exit 1; }
bash redo/run_one.sh er 13 "$PLANS" "$DEST" 1000 1 make >> runs/redo_er13.log 2>&1
tail -3 runs/redo_er13.log
echo "두 편 끝 $(date +%T)"
