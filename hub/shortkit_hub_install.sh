#!/usr/bin/env bash
# 숏폼 기초 키트 전용 작업공간 준비. 메인 서버(우분투)에서 실행한다:
#   sudo bash ~/shortkit_hub_install.sh
#
# 하는 일
#   1. 허브 계정 admin 에 키트 전용 작업공간 shortkit 을 만든다 (이미 있으면 그대로 쓴다)
#   2. 그 작업공간에 음성 노드(ComfyUI-Qwen-TTS 1.0.7, f8f029f)와 자막 노드(ComfyUI_essentials 1.1.0)를 넣는다
#   3. 한글 자막 글꼴 NotoSansCJK-Bold.otf 를 넣는다
#   4. 음성 모델은 받지 않는다. 허브에 이미 있는 /srv/models/TTS/Qwen3-TTS 를 링크로 연결한다
#   5. 편집 공간을 다시 시작하고, 노드와 글꼴이 보이는지 확인한다
#
# 기존 작업공간(admin-main 등)에 넣지 않는 이유:
#   거기 있는 ComfyUI-QwenTTS 와 이 음성 노드가 같은 파이썬 모듈 이름(qwen_tts)을 쓴다.
#   한 ComfyUI 안에서는 먼저 불러온 쪽 코드를 둘 다 쓰게 된다. 두 코드는 다르다
#   (CustomVoice 의 non_streaming_mode 기본값이 서로 반대). 그래서 목소리가 키트와 달라지거나,
#   기존 작업이 달라질 수 있다.
#
# 다른 작업공간과 GPU 대기열은 건드리지 않는다. 여러 번 실행해도 된다.
set -euo pipefail

HUB_USER="${HUB_USER:-admin}"
ENV_NAME="${ENV_NAME:-shortkit}"
SLUG="$HUB_USER-$ENV_NAME"
ED="mgs-ed-$SLUG"

FB_REPO=https://github.com/flybirdxx/ComfyUI-Qwen-TTS
FB_COMMIT=f8f029f
ES_REPO=https://github.com/cubiq/ComfyUI_essentials
ES_COMMIT=9d9f4bedfc9f0321c19faf71855e228c93bd0dc9
FONT_URL=https://github.com/notofonts/noto-cjk/raw/main/Sans/OTF/Korean/NotoSansCJKkr-Bold.otf
TTS_DIR=/srv/models/TTS/Qwen3-TTS   # 컨테이너 안 경로 (공용 모델, 읽기 전용)

say() { printf '\n== %s\n' "$*"; }
die() { printf '\n[중단] %s\n' "$*" >&2; exit 1; }
running() { [[ "$(docker inspect -f '{{.State.Running}}' "$ED" 2>/dev/null)" == "true" ]]; }

[[ $EUID -eq 0 ]] || die "sudo 로 실행하세요: sudo bash $0"

HUB=$(docker ps -q --filter label=com.docker.compose.service=hub | head -n1)
[[ -n "$HUB" ]] || die "허브 컨테이너를 찾지 못했습니다 (sudo docker ps 로 확인)"
PG=$(docker ps -q --filter label=com.docker.compose.service=postgres | head -n1)

say "1/5 작업공간 $SLUG 만들기"
docker exec "$HUB" python -m app.cli --by "${SUDO_USER:-root}" create-env "$HUB_USER" "$ENV_NAME"
for _ in $(seq 1 30); do
  running && break
  docker start "$ED" >/dev/null 2>&1 || true
  sleep 2
done
running || die "편집 공간 $ED 가 실행되지 않습니다. 포털에서 이 작업공간을 '다시 시작'한 뒤 다시 실행하세요"

say "2/5 노드·글꼴·패키지 설치, 음성 모델 연결 (몇 분 걸림)"
INNER=$(cat <<'IN'
set -euo pipefail
umask 0002
PY=/env/venv/bin/python
cd /env/ComfyUI/custom_nodes
echo "-- ComfyUI $(git -C /env/ComfyUI describe --tags 2>/dev/null || echo '?')"

echo "-- 음성 노드 ComfyUI-Qwen-TTS ($FB_COMMIT)"
[[ -d ComfyUI-Qwen-TTS/.git ]] || git clone --quiet "$FB_REPO" ComfyUI-Qwen-TTS
git -C ComfyUI-Qwen-TTS cat-file -e "$FB_COMMIT^{commit}" 2>/dev/null || git -C ComfyUI-Qwen-TTS fetch --quiet origin
git -C ComfyUI-Qwen-TTS -c advice.detachedHead=false checkout --quiet "$FB_COMMIT"

echo "-- 자막 노드 comfyui_essentials ($ES_COMMIT)"
[[ -d comfyui_essentials/.git ]] || git clone --quiet "$ES_REPO" comfyui_essentials
git -C comfyui_essentials cat-file -e "$ES_COMMIT^{commit}" 2>/dev/null || git -C comfyui_essentials fetch --quiet origin
git -C comfyui_essentials -c advice.detachedHead=false checkout --quiet "$ES_COMMIT"

echo "-- 한글 자막 글꼴"
F=comfyui_essentials/fonts/NotoSansCJK-Bold.otf
if [[ ! -s "$F" ]]; then
  curl -fsSL --retry 3 -o "$F.part" "$FONT_URL"
  mv "$F.part" "$F"
fi
SZ=$(stat -c %s "$F")
[[ "$SZ" -gt 10000000 ]] || { echo "글꼴 크기가 이상합니다: $SZ bytes"; exit 1; }
echo "   $F ($SZ bytes)"

echo "-- 파이썬 패키지 (torch 묶음은 /env/constraints.txt 로 고정되어 바뀌지 않음)"
# onnxruntime-openvino 대신 일반 onnxruntime: 이 키트가 쓰는 12Hz 모델은 onnx 를 쓰지 않고, 불러올 때만 필요하다
REQ=/state/cache/shortkit-fb-req.txt
grep -v -i '^onnxruntime-openvino' ComfyUI-Qwen-TTS/requirements.txt > "$REQ"
"$PY" -m pip install --progress-bar off -r "$REQ" onnxruntime kornia 'transformers>=4.57.0,<5.0.0' </dev/null

echo "-- 음성 모델 연결 (받지 않음)"
[[ -f "$TTS_DIR/Qwen3-TTS-12Hz-1.7B-CustomVoice/model.safetensors" ]] || { echo "공용 음성 모델이 없습니다: $TTS_DIR"; exit 1; }
[[ -f "$TTS_DIR/Qwen3-TTS-Tokenizer-12Hz/model.safetensors" ]] || { echo "공용 토크나이저가 없습니다: $TTS_DIR"; exit 1; }
M=/env/ComfyUI/models/qwen-tts
if [[ -L "$M" || ! -e "$M" ]]; then
  ln -sfn "$TTS_DIR" "$M"
else
  echo "   $M 가 실제 폴더로 이미 있어 그대로 둡니다"
fi
ls -ld "$M"

echo "-- 불러오기 점검 (SoX could not be found 경고는 무시해도 됨)"
"$PY" -c 'import onnxruntime, sox, librosa, soundfile, einops, tiktoken, sentencepiece, accelerate, kornia, transformers; print("   transformers", transformers.__version__, "/ onnxruntime", onnxruntime.__version__)'
# 노드는 qwen_tts 를 못 불러와도 목록에는 나타난다. 그래서 따로 불러 본다
"$PY" -c 'import sys; sys.path.insert(0, "/env/ComfyUI/custom_nodes/ComfyUI-Qwen-TTS"); import qwen_tts; print("   qwen_tts 불러오기 통과:", qwen_tts.__file__)'
IN
)
docker exec \
  -e HOME=/state/home -e XDG_CACHE_HOME=/state/cache -e PIP_CACHE_DIR=/state/cache/pip \
  -e HF_HOME=/state/cache/huggingface -e PYTHONPYCACHEPREFIX=/state/cache/pycache \
  -e PIP_CONSTRAINT=/env/constraints.txt -e PIP_DISABLE_PIP_VERSION_CHECK=1 \
  -e FB_REPO="$FB_REPO" -e FB_COMMIT="$FB_COMMIT" -e ES_REPO="$ES_REPO" -e ES_COMMIT="$ES_COMMIT" \
  -e FONT_URL="$FONT_URL" -e TTS_DIR="$TTS_DIR" \
  "$ED" bash -c "$INNER"

say "3/5 편집 공간 다시 시작 (새 노드 불러오기)"
T0=$(date -u +%Y-%m-%dT%H:%M:%SZ)
docker restart -t 20 "$ED" >/dev/null
up=0
for _ in $(seq 1 90); do
  if docker exec "$ED" curl -sf -o /dev/null http://127.0.0.1:8188/system_stats; then up=1; break; fi
  sleep 2
done
[[ $up -eq 1 ]] || die "ComfyUI 가 3분 안에 뜨지 않았습니다. 로그: sudo docker logs --tail 80 $ED"

say "4/5 노드·글꼴 확인"
LOG=$(docker logs --since "$T0" "$ED" 2>&1 || true)
if grep -E "IMPORT FAILED.*(ComfyUI-Qwen-TTS|comfyui_essentials)|Qwen3-TTS\] Critical Import Error" <<<"$LOG"; then
  die "노드를 불러오지 못했습니다. 위 줄과 'sudo docker logs --tail 200 $ED' 를 확인하세요"
fi
CHECK=$(cat <<'IN'
import json, urllib.request
d = json.load(urllib.request.urlopen("http://127.0.0.1:8188/object_info", timeout=180))
bad = 0
for n in ("FB_Qwen3TTSCustomVoice", "DrawText+"):
    ok = n in d
    print(("   통과 " if ok else "   없음 ") + n)
    bad += not ok
fonts = d.get("DrawText+", {}).get("input", {}).get("required", {}).get("font", [[]])[0]
ok = "NotoSansCJK-Bold.otf" in fonts
print(("   통과 " if ok else "   없음 ") + "글꼴 NotoSansCJK-Bold.otf")
bad += not ok
raise SystemExit(1 if bad else 0)
IN
)
if ! docker exec "$ED" /env/venv/bin/python -c "$CHECK"; then
  docker logs --tail 300 "$ED" 2>&1 | grep -E "IMPORT FAILED|Import Error|Error" | tail -20 || true
  die "노드나 글꼴이 보이지 않습니다. 위 오류를 확인하세요"
fi

say "5/5 결과"
PORT=""
if [[ -n "$PG" ]]; then
  PORT=$(docker exec "$PG" psql -U mgs -d mgs -tAc "SELECT port FROM envs WHERE slug='$SLUG'" 2>/dev/null | tr -d '[:space:]' || true)
fi
echo "작업공간: $SLUG   포트: ${PORT:-포털에서 확인}"
echo "음성 모델: /env/ComfyUI/models/qwen-tts -> $TTS_DIR (링크, 받지 않음)"
echo "다른 작업공간과 GPU 대기열은 건드리지 않았습니다. 이 포트 번호를 알려 주세요."
