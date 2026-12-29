#!/bin/bash
# 대본 v6 방식 예시 1편(e6v13 = EP.13 에니그마). 12-21 사용자 "팀원전달_대본v6 방식으로 예시용 숏폼 하나, 다음 대기열 편으로".
# 1) 길이 재기  2) 자막 없는 경량판으로 생성(화면 실행기 e 접두가 보냄)  3) 팀원 burn_subs 로 덩어리 자막 입히기(Whisper)  4) 끝 Elixir 카드
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch
PY=/c/Users/shj04/miniconda3/envs/sec_env/python.exe
WPY=/d/Sam_261006/venvs/whisper/Scripts/python.exe
K="C:/Users/shj04/Downloads/숏폼기초키트_v0.1"
PLANS="$K/output/plans_v6ex"
WF="$K/output/elx_js/workflows/shorts_kit_api_hub_lite_nosub.json"
DEST="C:/Users/shj04/Downloads/숏폼/StatUpAI_예시_대본v6방식_EP13_20261221"
mkdir -p "$DEST/_자막없는_원본"

echo "길이 재기 시작 $(date +%T)"
$PY -X utf8 cutlist_driver.py --ids 13 --prefix e6v --plans-dir "$PLANS" --no-llm > runs/cutlist_e6v13.log 2>&1
tail -1 runs/cutlist_e6v13.log
echo "생성 시작 $(date +%T)"
$PY -X utf8 gen_driver.py --ids 13 --prefix e6v --plans-dir "$PLANS" --deliver "$DEST/_자막없는_원본" --cycle-offset 900 --workflow "$WF" > runs/gen_e6v13.log 2>&1
tail -1 runs/gen_e6v13.log
[ -f runs/e6v13.json ] || { echo "생성 실패 → 끝"; exit 1; }

eval "$($PY -X utf8 -c "
import json; d=json.load(open('runs/e6v13.json',encoding='utf-8'))['files']
print(f'MP4=\"{d[\"mp4\"]}\"; BGM=\"{d.get(\"bgm\",\"\")}\"')")"
echo "자막 입히기 시작 $(date +%T): $MP4"
cd "$K"
$WPY -I output/elx_js/tools/burn_subs.py --mp4 "$MP4" --plan "$PLANS/e6v13.json" --cutlist "output/preprod/e6v13/cutlist.txt" --workflow "$WF" --fontsdir "D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/v6ex/fonts" > /d/Sam_261006/ComfyUI-MCP-/shortkit_batch/runs/burn_e6v13.log 2>&1 || { echo "자막 입히기 실패"; tail -5 /d/Sam_261006/ComfyUI-MCP-/shortkit_batch/runs/burn_e6v13.log; exit 1; }
cd /d/Sam_261006/ComfyUI-MCP-/shortkit_batch
SUB="${MP4%.mp4}_sub.mp4"
$PY -X utf8 endcard.py --mp4 "$SUB" --id 13 --out "$DEST/13_EP.13_에니그마_암호와_양자_파워_v6자막.mp4" ${BGM:+--bgm "$BGM"} > runs/endcard_e6v13.log 2>&1 || { echo "끝 카드 실패"; tail -5 runs/endcard_e6v13.log; exit 1; }
cp "${MP4%.mp4}_sub.ass" "$DEST/13_EP.13_자막.ass"
echo "끝 $(date +%T): $DEST/13_EP.13_에니그마_암호와_양자_파워_v6자막.mp4"
