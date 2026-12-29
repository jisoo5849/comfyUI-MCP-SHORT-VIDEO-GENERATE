#!/bin/bash
# 한 편 만들기(12-21, 팀원전달 자막 + 띄어읽기 고른 목소리):
#   길이 재기 → [목소리 고르기 tts_pick] → 자막 없는 경량판 생성(화면 실행기, 끝 카드·점검은 after_run)
#   → 팀원전달 방식 자막 입히기(burn_subs: Noto Sans KR Black 80·테두리 7·높이 55%·한 줄 덩어리) → 끝 Elixir 2초 카드
# 사용: bash redo/run_one.sh <앞글자> <편 번호> <기획 폴더> <전달 폴더> <사이클 더할 값> [목소리 고르기 1|0, 기본 1] [all|prep|make, 기본 all]
#   prep = 길이 재기·목소리 고르기만, make = 생성부터(앞 편 생성 중에 다음 편 prep 을 돌려 시간을 줄일 때. 두 편의 같은 단계를 동시에 돌리지 말 것:
#   cutlist_driver·gen_driver 는 상태 파일을 통째로 다시 씀)
#   기획 폴더의 <앞글자><번호 2자리>.json 에 컷마다 subtitle(읽는 대사)·phrases(화면 덩어리)가 있어야 한다.
# 돌고 있는 이 파일은 고치지 말 것(bash 는 실행 중에 파일을 이어 읽음 — 12-21 v6 예시 때 겪음).
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch || exit 1
PRE=$1; N=$2; PLANS=$3; DEST=$4; OFF=$5; PICK=${6:-1}; STEPS=${7:-all}
SID=$(printf "%s%02d" "$PRE" "$((10#$N))")
NN=$(printf "%02d" "$((10#$N))")
HERE=/d/Sam_261006/ComfyUI-MCP-/shortkit_batch
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
WPY=/d/Sam_261006/venvs/whisper/Scripts/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
WF="$K/output/elx_js/workflows/shorts_kit_api_hub_lite_nosub.json"
FONTS="D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/v6ex/fonts"
mkdir -p "$DEST/_자막없는_원본"

if [ "$STEPS" != make ]; then
echo "$SID 길이 재기 $(date +%T)"
$PY -X utf8 cutlist_driver.py --ids "$N" --prefix "$PRE" --plans-dir "$PLANS" --no-llm > "runs/cutlist_$SID.log" 2>&1
[ -f "$K/output/preprod/$SID/cutlist.txt" ] || { echo "$SID 컷 목록 없음 → 끝"; exit 1; }

if [ "$PICK" = 1 ]; then
  echo "$SID 목소리 고르기 $(date +%T)"
  PYTHONIOENCODING=utf-8 $WPY -X utf8 tts_pick.py --sid "$SID" --workflow "$WF" > "runs/pick_$SID.log" 2>&1 \
    || { echo "$SID 목소리 고르기 실패 → 끝"; tail -5 "runs/pick_$SID.log"; exit 1; }
  tail -1 "runs/pick_$SID.log"
fi
[ "$STEPS" = prep ] && { echo "$SID 준비 끝 $(date +%T)"; exit 0; }
fi

echo "$SID 생성 $(date +%T)"
$PY -X utf8 gen_driver.py --ids "$N" --prefix "$PRE" --plans-dir "$PLANS" --deliver "$DEST/_자막없는_원본" \
    --cycle-offset "$OFF" --workflow "$WF" > "runs/gen_$SID.log" 2>&1
[ -f "runs/$SID.json" ] || { echo "$SID 생성 실패 → 끝"; tail -3 "runs/gen_$SID.log"; exit 1; }
eval "$($PY -X utf8 -c "
import json
d = json.load(open('runs/$SID.json', encoding='utf-8'))['files']
print(f'MP4=\"{d[\"mp4\"]}\"; BGM=\"{d.get(\"bgm\", \"\")}\"')")"

echo "$SID 자막 입히기 $(date +%T)"
cd "$K" || exit 1
$WPY -I -X utf8 output/elx_js/tools/burn_subs.py --mp4 "$MP4" --plan "$PLANS/$SID.json" --cutlist "output/preprod/$SID/cutlist.txt" \
    --workflow "$WF" --fontsdir "$FONTS" > "$HERE/runs/burn_$SID.log" 2>&1 || { echo "$SID 자막 입히기 실패 → 끝"; tail -5 "$HERE/runs/burn_$SID.log"; exit 1; }
cd "$HERE" || exit 1
SUB="${MP4%.mp4}_sub.mp4"
NAME=$(ls "$DEST/_자막없는_원본" | grep "^${NN}_.*\.mp4$" | head -1)
[ -n "$NAME" ] || NAME="${NN}_${SID}.mp4"
$PY -X utf8 endcard.py --mp4 "$SUB" --id "$((10#$N))" --out "$DEST/$NAME" ${BGM:+--bgm "$BGM"} > "runs/endcard_$SID.log" 2>&1 \
    || { echo "$SID 끝 카드 실패 → 끝"; tail -5 "runs/endcard_$SID.log"; exit 1; }
cp "${MP4%.mp4}_sub.ass" "$DEST/${NAME%.mp4}_자막.ass"
echo "$SID 끝 $(date +%T) → $DEST/$NAME"
