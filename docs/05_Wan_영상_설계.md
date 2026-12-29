# Wan 2.2 영상 설계 (2026-12-08)

- StatUpAI 숏폼의 장면 영상을 LTX-2.5 대신 Wan 2.2 I2V 14B로 만드는 설계와 시험 기록입니다.
- 비교 결과 요약은 [02_StatUpAI_숏폼_제작_설계.md](02_StatUpAI_숏폼_제작_설계.md)의 "영상 모델 비교"에도 있습니다.
- 2026-12-08 기준으로 완성본은 모두 LTX로 만들었고, Wan은 시험만 했습니다.

## 1. 왜 시험했나

- 사용자 질문: "배경음을 따로 생성하니까 굳이 LTX 쓰지 않고, Wan 모델이나 MiniMax 사용하면 안 될까?"
- LTX-2.5는 영상과 효과음을 한 번에 만들지만, 30초판 01번에서는 다섯 장면 모두 그림을 바꿨습니다.
  - 예: 글자 깨짐, 화살표 사라짐, 화면 밀림(최대 84px).
- 배경음악은 ACE-Step이 따로 만들기 때문에, 소리 없는 영상 모델로 바꿔도 음악은 그대로 쓸 수 있습니다.
- 그래서 메인 서버에 이미 있는 Wan 2.2로 같은 그림을 움직여 보았습니다.

## 2. 메인 서버에 있는 Wan 모델

| 종류 | 파일 | 이 설계에서 |
|---|---|---|
| Wan 2.2 I2V 14B 고노이즈 | `wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors` | 씀 (앞 2스텝) |
| Wan 2.2 I2V 14B 저노이즈 | `wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors` | 씀 (뒤 2스텝) |
| 4스텝 LoRA (고·저) | `wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise` / `_low_noise` | 씀 (세기 1) |
| 글 인코더 | `umt5_xxl_fp8_e4m3fn_scaled.safetensors` (type wan) | 씀 |
| VAE | `wan_2.1_vae.safetensors` | 씀 |
| 그 밖의 Wan | Wan 2.2 T2V·TI2V 5B·S2V·Fun·Animate, Wan 2.1 묶음, Kijai WanVideoWrapper 노드 | 안 씀 |

- 모델 경로는 공식 ComfyUI 템플릿 `video_wan2_2_14B_i2v`(4스텝 경로)를 그대로 따랐습니다.
  - 예: 템플릿 원본은 `workflows/wan_templates/`에 있습니다.

## 3. 설계도

### 전체 흐름

```mermaid
flowchart LR
    subgraph PC1["내 PC (기획·그림)"]
        A["고른 장면 그림 5장<br/>+ 끝 카드 그림"] --> B["build_wan.py / build_wan2.py<br/>서버 작업 JSON"]
    end
    subgraph SV["메인 GPU 서버 (ComfyUI)"]
        C["장면마다 Wan 2.2 I2V<br/>704×1280, 16fps, 소리 없음"]
    end
    subgraph PC2["내 PC (마무리)"]
        D["wan_wait.py / wan_wait2.py<br/>장면 영상 받기"] --> E["wan_story.py / wan_story2.py<br/>24fps 변환·자르기·이어 붙이기"]
        F["같은 편의 배경음악<br/>music_*.mp3 (-12dB)"] --> E
        E --> G["post.py<br/>자막·Elixir 카드"]
        G --> H["vcompare·shake·눈 검수"]
    end
    B -- "업로드 + 화면에서 실행" --> C --> D
```

### 서버 작업 노드 그래프 (장면 한 개)

```mermaid
flowchart TB
    subgraph SHARED["모든 장면이 함께 쓰는 노드"]
        U1["UNETLoader<br/>I2V 고노이즈 14B"] --> L1["LoraLoaderModelOnly<br/>4스텝 LoRA 고"] --> S1["ModelSamplingSD3<br/>shift 5"]
        U2["UNETLoader<br/>I2V 저노이즈 14B"] --> L2["LoraLoaderModelOnly<br/>4스텝 LoRA 저"] --> S2["ModelSamplingSD3<br/>shift 5"]
        T["CLIPLoader<br/>umt5 (wan)"]
        V["VAELoader<br/>wan_2.1_vae"]
        N["CLIPTextEncode<br/>부정 글 (cfg 1이라 계산 안 됨)"]
        T --> N
    end
    subgraph SCENE["장면 k"]
        I["LoadImage<br/>sf67_sNN_kK.png"]
        P["CLIPTextEncode<br/>움직임 글"]
        W["WanImageToVideo (시험 1·A안)<br/>WanFirstLastFrameToVideo (B안)<br/>704×1280, length"]
        K1["KSamplerAdvanced<br/>스텝 0→2, 노이즈 넣음,<br/>남은 노이즈 넘김"]
        K2["KSamplerAdvanced<br/>스텝 2→끝, 노이즈 안 넣음"]
        D["VAEDecode"] --> CV["CreateVideo 16fps"] --> SV["SaveVideo<br/>sf67wan.../scene k"]
        I --> W
        P --> W
        W --> K1 --> K2 --> D
    end
    T --> P
    N --> W
    V --> W
    V --> D
    S1 --> K1
    S2 --> K2
```

- 장면 하나는 노드 8개이고, 모든 장면이 함께 쓰는 노드는 9개입니다.
  - 예: 시험 1은 9 + 6장면×8 = 57노드, 시험 2는 9 + 11클립×8 = 97노드입니다.
- 샘플러 설정은 두 단계 모두 4스텝, cfg 1, euler, simple입니다.
- 시드는 LTX와 같게 20261207 + 편 번호×10 + 장면 번호로 고정합니다(저노이즈 단계는 노이즈를 넣지 않아 시드 0).

## 4. 시험별 설정

| 항목 | 시험 1 (`build_wan.py`) | 시험 2 A안 (`build_wan2.py`) | 시험 2 B안 (`build_wan2.py`) |
|---|---|---|---|
| 영상 판 노드 | WanImageToVideo | WanImageToVideo | WanFirstLastFrameToVideo (첫·끝 모두 같은 그림) |
| 장면 1~5 길이 (16fps) | 97·89·89·89·109프레임 (장면 길이보다 조금 길게) | 81프레임씩 (Wan이 배운 길이) | 81프레임씩 |
| 끝 카드 | 17프레임 | 17프레임 (A·B가 함께 씀) | A안 것을 씀 |
| 움직임 글 | LTX 영상 글에서 "Sound:" 문장만 뺌 | Wan용으로 새로 씀 (아래) | A안과 같음 |
| 부정 글 | 카메라 움직임·새 글자 금지 | 새 글자·상자·깨진 글자 금지 | A안과 같음 |
| 24fps로 맞추기 | 프레임 섞기 후 자르기 | 장면 길이에 맞춰 늘린 뒤 프레임 섞기 (1.08~1.34배) | A안과 같음 |
| 상태 | 끝 (2026-12-08) | 중지 (GPU 메모리 부족, 사용자 지시) | 중지 |

- 시험 1의 16fps 길이는 `4 × ceil((24fps 프레임 / 24 × 16 − 1) / 4) + 1`로 계산합니다.
  - 예: 장면 1은 145프레임(6.0초) → 97프레임(6.06초)입니다.
- 시험 2의 늘림 배율은 `(장면 프레임 + 2) / 24 ÷ (81 / 16)`입니다.
  - 예: 장면 1은 147/24 ÷ 5.06 = 1.21배, 장면 2~4는 1.08배, 장면 5는 1.34배입니다.

### 시험 2 움직임 글 (01번)

- 공통 앞부분은 그림을 그대로 두라는 말입니다.
  - "A clean flat blueprint infographic on dark navy blue grid paper, shown exactly as in the first frame. The camera is locked and completely still. Every title, label, box, icon and line stays exactly as it is, sharp and unchanged; nothing is added, removed, redrawn or rewritten. The lower half of the picture stays plain empty dark navy grid paper with nothing in it. Only soft light moves: "
- 뒷부분은 장면마다 빛만 움직이게 씁니다.

| 장면 | 뒷부분 (빛의 움직임) |
|---|---|
| 1 | 두 초시계 바늘이 천천히 돌고 초록 체크 표시가 부드럽게 밝아짐 |
| 2 | 세 상자 사이의 원래 화살표를 따라 작은 하늘색 빛 점이 움직임 |
| 3 | 회로선 네 개를 따라 빛 점이 달리고, 게이트 상자가 은은히 깜빡이며, 막대가 부드럽게 빛남 |
| 4 | 위 상자에서 아래 상자로 짧은 화살표를 따라 빛 점이 내려감 |
| 5 | 문서 페이지 위로 얇은 빛줄이 천천히 훑어 내려감 |

- 시험 1에서 Wan이 아래쪽 빈 곳에 글자를 새로 그린 것을 막으려고 "아래 절반은 빈 모눈"을 글로 적었습니다.
- B안은 끝 프레임을 원래 그림으로 고정해, 영상 중간에 그림이 바뀌어도 끝에는 돌아오게 하려는 시험입니다.
- 4스텝 경로는 cfg 1이라 부정 글이 결과에 영향을 주지 않으므로, 막는 말은 움직임 글에 넣어야 합니다.

## 5. 내 PC 후처리

- Wan 영상은 16fps이고 소리가 없어, 내 PC에서 ffmpeg로 숏폼 형식에 맞춥니다.
  1. `framerate=fps=24`로 프레임을 섞어 24fps로 바꿉니다.
  2. 720×1280으로 키우고(bicubic), 모자라면 마지막 프레임을 늘린 뒤(`tpad`) 장면 길이로 자릅니다.
  3. 여섯 장면을 이어 붙여 718프레임(29.9초)으로 맞춥니다.
  4. 같은 편의 배경음악(`music_*.mp3`)을 -12dB로 넣습니다. 효과음은 없습니다.
  5. `post.py`로 자막과 Elixir 카드를 입힙니다(LTX 영상과 같은 방법).
- 검수는 LTX 영상과 같게 `vcompare.py`(바뀐 장면 점수), 검수표 눈 확인, `shake.py`(흔들림)로 합니다.

## 6. 시험 1 결과 (01번, 2026-12-08)

| 항목 | LTX-2.5 | Wan 2.2 14B (4스텝) |
|---|---|---|
| 서버 시간 (6장면) | 189초 | 987초 (모델 불러오기 포함) |
| 흔들림 (장면별 최대) | 2.27px, 밀림 최대 84px | 0.008px, 밀림 최대 0.4px |
| 바뀐 장면 점수 (장면 1~5) | (눈 검수로 5장면 모두 바뀜) | 46·21·63·20·40 |
| 그림을 바꾼 장면 | 5/5 | 5/5 |
| 바뀐 모양 | 글자 깨짐, 화살표 사라짐, 화면 밀림 | 아래쪽 빈 곳에 깨진 글자·상자·단계를 새로 그림 |

- Wan은 카메라를 완전히 고정했지만, 자막 자리로 비워 둔 아래쪽을 뜻 없는 글자와 상자로 채웠습니다.
  - 예: 장면 4 파이프라인 아래에 없던 단계 "SRORIOHS", "AGOBTIN", 장면 2 아래에 "OUR INTODEL" 상자.
- 결론: 이 도식형 숏폼에는 Wan 4스텝이 LTX보다 낫지 않았고, 시간은 약 5.2배 걸렸습니다.
- 사용자 반응: "wan으로 깨지는 게 정말 많네? 다시 한번 생성해 줘 시범용으로" → 시험 2를 설계했습니다.

## 7. 시험 2 상태 (중지)

- 작업 JSON(`tests/wan_2026-12-08/trial2/w01_t2.json`, 97노드, 클립 11개)은 만들어 서버 input 폴더에 올려 두었습니다.
- 첫 실행은 다른 작업이 GPU를 쓰고 있어 메모리 부족으로 멈췄습니다.
  - 예: 장치 71GB 중 빈 곳 94MiB, 이 작업이 잡은 6.4GiB에서 더 잡지 못함.
- 사용자 지시 "GPU 사용 중이면 좀 이따가 다시 해, 일단 중지해"로 다시 넣은 작업을 중단했고, 대기열은 비어 있습니다.
- 다시 할 때는 사용자 요청을 받은 뒤 다음 순서로 합니다.
  1. 서버 화면에서 `w01_t2.json`을 불러와 시드를 fixed로 두고 실행합니다.
  2. `python -X utf8 wan_wait2.py <작업 번호> 1`로 클립을 받고 A안·B안 영상을 만듭니다.
  3. 시험 1, LTX와 나란히 비교해 검수하고, 결과를 이 문서와 진행 기록에 적습니다.
- [TBD] Wan 전체 품질 경로(LoRA 없이 20스텝, cfg 3.5, 부정 글 계산)는 시험하지 않았고, 시간은 4스텝의 몇 배로 예상됩니다.

## 8. MiniMax H3를 쓰지 않은 이유

- 메인 서버에 가중치는 있습니다.
- 2026-11에 확인한 라이선스가 한국(EU·영국·미국도)을 사용 지역에서 빼고, 지역 밖에서 출력물을 쓰는 것을 금지합니다.
- 그래서 시험하지 않았고, 쓰려면 법무 확인이 먼저입니다.

## 9. 파일

| 위치 | 내용 |
|---|---|
| `statupai_shorts/src/build_wan.py` | 시험 1 서버 작업 만들기 (`<편> <출력 json> [끝 카드]`) |
| `statupai_shorts/src/wan_wait.py` | 시험 1 작업 기다리기·받기·서버 시간 |
| `statupai_shorts/src/wan_story.py` | 시험 1 장면 영상 → 24fps 30초 영상 + 배경음악 |
| `statupai_shorts/src/wan_cmp_video.py` | LTX·Wan 나란히 비교 영상과 Wan 자막본 만들기 |
| `statupai_shorts/src/shk_cmp.py` | LTX·Wan 흔들림 비교 |
| `statupai_shorts/src/build_wan2.py` | 시험 2 서버 작업 만들기 (A·B안 한 작업) |
| `statupai_shorts/src/wan_wait2.py` | 시험 2 작업 기다리기·받기, A·B안 영상 만들기 |
| `statupai_shorts/src/wan_story2.py` | 시험 2 클립 늘리기 → 24fps 30초 영상 + 배경음악 |
| `statupai_shorts/tests/wan_2026-12-08/` | 시험 1 결과 (16fps 클립, 24fps 영상, 비교 영상, 검수표, 작업 JSON) |
| `statupai_shorts/tests/wan_2026-12-08/trial2/` | 시험 2 작업 JSON |
| `workflows/wan_templates/` | 공식 ComfyUI Wan 2.2 템플릿 원본 (I2V, 첫·끝 프레임) |
