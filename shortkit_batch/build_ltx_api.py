"""키트 허브용 API 워크플로의 영상 단계(I2V)를 Wan 2.2 → LTX 2.5 22B distilled 로 바꾼 사본을 만든다.

  <sec_env python> -X utf8 build_ltx_api.py
  → 키트 workflows/shorts_kit_api_hub_ltx.json (원본 shorts_kit_api.json·허브 사본 shorts_kit_api_hub.json 은 그대로)

사용자 12-08: "앞으로 LTX 2.5 distilled로 만들어줘", 소리는 따로(키트 목소리·배경음, LTX 소리는 버림).

컷 칸(24개)마다:
- N:340:* (Wan: 모델 2·LoRA 2·샘플러 2·WanImageToVideo·VAE 풀기)를 지우고 LTX 노드로 바꾼다. 출력 N:340:94(CreateVideo)는 id 를 그대로 둬서
  뒤(N:341 프레임 → 720x1280 → 자막 → 대사)는 손대지 않는다.
- LTX 는 프레임 수가 8n+1 이고 24fps 에서 잘 돌므로: N:304 fps 16 → 24, N:325 컷 길이 올림 4프레임 → 8프레임 단위,
  N:324 실제 길이는 round 로(부동소수 오차로 한 프레임 어긋나지 않게).
- 12-07 메인 숏폼(LTX-2.5 distilled)과 같은 설정: 1단계 352x640 → 잠재 2배 업스케일 → 2단계 704x1280, euler_ancestral,
  ManualSigmas 두 벌, LTXVDualCFGGuider cfg 1.0, VAEDecodeTiled. 첫 프레임은 Qwen-Image 그림(N:330:231)을 LTXVPreprocess 해서 씀.
- 영상 글 = "첫 프레임" 문장 + 장면(영문) + 움직임 + 공통 움직임(노드 12) + 고정 문장(카메라·모양·글자).
  12-07 교훈: 고정 문장이 없으면 물체가 자라거나 글자가 흐름.
공용 로더(모델·VAE·글 인코더·업스케일러·시그마·부정 글)는 맨 위 노드 9301~9312 하나씩만 두고 모든 컷이 같이 쓴다.
"""
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
KIT = Path(r"C:\Users\shj04\Downloads\숏폼기초키트_v0.1")
SRC = KIT / "workflows" / "shorts_kit_api_hub.json"
DST = KIT / "workflows" / "shorts_kit_api_hub_ltx.json"

FIRST = "Use the provided start image as the first frame."
LOCK = ("The camera is completely still and locked: no zoom, no pan, no camera shake. Every object keeps its exact shape, "
        "size and color, and stays sharp. No new objects, no text, no letters and no numbers appear. "
        "Smooth, slow, physically plausible motion only.")
NEG = ("blurry, low quality, distorted, warping, morphing shapes, melting, flickering, jitter, camera shake, text, letters, "
       "numbers, watermark, people, hands, faces")


def node(cls, title, **inputs):
    return {"inputs": inputs, "class_type": cls, "_meta": {"title": title}}


def main():
    api = json.loads(SRC.read_text(encoding="utf-8"))
    for k in ("9301", "9302", "9303", "9304", "9306", "9307", "9309", "9310", "9311", "9312"):
        assert k not in api, k
    api["9301"] = node("UNETLoader", "LTX-2.5 영상 모델(distilled)",
                       unet_name="ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors", weight_dtype="default")
    api["9302"] = node("VAELoader", "LTX-2.5 영상 VAE", vae_name="ltx-2.5-video-vae-bf16.safetensors")
    api["9303"] = node("VAELoader", "LTX-2.5 소리 VAE(모델 구조상 필요, 소리는 버림)", vae_name="ltx-2.5-audio-vae-bf16.safetensors")
    api["9304"] = node("CLIPLoader", "LTX-2.5 글 인코더",
                       clip_name="gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors", type="ltxv", device="default")
    api["9306"] = node("LatentUpscaleModelLoader", "LTX-2.5 2배 업스케일러",
                       model_name="ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors")
    api["9307"] = node("KSamplerSelect", "LTX 샘플러", sampler_name="euler_ancestral")
    api["9309"] = node("ManualSigmas", "LTX 1단계 시그마", sigmas="1.0, 0.99375, 0.9875, 0.98125, 0.975, 0.909375, 0.725, 0.421875, 0.0")
    api["9310"] = node("ManualSigmas", "LTX 2단계 시그마", sigmas="0.85, 0.7250, 0.4219, 0.0")
    api["9311"] = node("CLIPTextEncode", "LTX 부정 글", text=NEG, clip=["9304", 0])
    api["9312"] = node("RandomNoise", "LTX 2단계 노이즈", noise_seed=42)

    slots = sorted({k.split(":")[0] for k in api if k.count(":") >= 1}, key=int)
    for P in slots:
        old = [k for k in api if k.startswith(f"{P}:340:")]
        keep94 = api[f"{P}:340:94"]
        for k in old:
            del api[k]
        api[f"{P}:304"]["inputs"]["value"] = 24
        api[f"{P}:304"]["_meta"]["title"] = "fps (LTX 24)"
        api[f"{P}:325"]["inputs"]["f_string"] = "8 * ceil(({a} + b) * a / 8) / a"
        api[f"{P}:325"]["_meta"]["title"] = "컷 길이 식 = 대사 + 여유, 8프레임 단위 올림(LTX 8n+1)"
        api[f"{P}:324"]["inputs"]["expression"] = "(round(a * b) + 1) / b"
        q = lambda i: f"{P}:340:{i}"  # noqa: E731
        api[q(901)] = node("StringConcatenate", "LTX 영상 글 1: 첫 프레임 + 장면", string_a=FIRST, string_b=[f"{P}:312", 0], delimiter=" ")
        api[q(902)] = node("StringConcatenate", "LTX 영상 글 2: + 움직임·공통", string_a=[q(901), 0], string_b=[f"{P}:321", 0], delimiter=" ")
        api[q(903)] = node("StringConcatenate", "LTX 영상 글 3: + 고정 문장", string_a=[q(902), 0], string_b=LOCK, delimiter=" ")
        api[q(904)] = node("CLIPTextEncode", "LTX 영상 글 인코딩", text=[q(903), 0], clip=["9304", 0])
        api[q(905)] = node("LTXVConditioning", "LTX fps 조건", positive=[q(904), 0], negative=["9311", 0], frame_rate=[f"{P}:304", 0])
        api[q(906)] = node("ComfyMathExpression", "LTX 프레임 수(8n+1)", expression="round(a * b) + 1",
                           **{"values.a": [f"{P}:322", 0], "values.b": [f"{P}:304", 0]})
        api[q(907)] = node("ComfyMathExpression", "fps 정수", expression="round(a)", **{"values.a": [f"{P}:304", 0]})
        api[q(908)] = node("ResizeImageMaskNode", "첫 프레임 크기 맞춤", input=[f"{P}:330:231", 0],
                           resize_type="scale longer dimension", **{"resize_type.longer_size": 1536}, scale_method="lanczos")
        api[q(909)] = node("LTXVPreprocess", "첫 프레임 전처리", image=[q(908), 0], img_compression=18)
        api[q(910)] = node("EmptyLTXVLatentVideo", "빈 영상(1단계 352x640)", width=352, height=640, length=[q(906), 1], batch_size=1)
        api[q(911)] = node("LTXVImgToVideoInplace", "1단계 첫 프레임", vae=["9302", 0], image=[q(909), 0], latent=[q(910), 0],
                           strength=1.0, bypass=False)
        api[q(912)] = node("LTXVEmptyLatentAudio", "빈 소리(버림)", frames_number=[q(906), 1], frame_rate=[q(907), 1], batch_size=1,
                           audio_vae=["9303", 0])
        api[q(913)] = node("LTXVConcatAVLatent", "영상+소리(1단계)", video_latent=[q(911), 0], audio_latent=[q(912), 0])
        api[q(914)] = node("RandomNoise", "1단계 노이즈(영상 시드)", noise_seed=[f"{P}:303", 0])
        api[q(915)] = node("LTXVDualCFGGuider", "가이더", model=["9301", 0], positive=[q(905), 0], negative=[q(905), 1],
                           video_cfg=1.0, audio_cfg=1.0)
        api[q(916)] = node("SamplerCustomAdvanced", "1단계 생성", noise=[q(914), 0], guider=[q(915), 0], sampler=["9307", 0],
                           sigmas=["9309", 0], latent_image=[q(913), 0])
        api[q(917)] = node("LTXVSeparateAVLatent", "나누기(1단계)", av_latent=[q(916), 0])
        api[q(918)] = node("LTXVLatentUpsampler", "2배 업스케일", samples=[q(917), 0], upscale_model=["9306", 0], vae=["9302", 0])
        api[q(919)] = node("LTXVImgToVideoInplace", "2단계 첫 프레임", vae=["9302", 0], image=[q(909), 0], latent=[q(918), 0],
                           strength=1.0, bypass=False)
        api[q(920)] = node("LTXVConcatAVLatent", "영상+소리(2단계)", video_latent=[q(919), 0], audio_latent=[q(917), 1])
        api[q(921)] = node("SamplerCustomAdvanced", "2단계 다듬기", noise=["9312", 0], guider=[q(915), 0], sampler=["9307", 0],
                           sigmas=["9310", 0], latent_image=[q(920), 0])
        api[q(922)] = node("LTXVSeparateAVLatent", "나누기(2단계)", av_latent=[q(921), 0])
        api[q(923)] = node("VAEDecodeTiled", "프레임 풀기(소리는 버림)", samples=[q(922), 0], vae=["9302", 0], tile_size=512, overlap=64,
                           temporal_size=64, temporal_overlap=16)
        keep94["inputs"]["images"] = [q(923), 0]
        keep94["inputs"]["fps"] = [f"{P}:304", 0]
        keep94["_meta"]["title"] = "Create Video (LTX 클립)"
        api[q(94)] = keep94
    # 끊긴 링크가 없는지
    bad = [(k, a, v[0]) for k, n in api.items() for a, v in n["inputs"].items()
           if isinstance(v, list) and len(v) == 2 and isinstance(v[0], str) and v[0] not in api]
    assert not bad, bad[:5]
    DST.write_text(json.dumps(api, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
    print(json.dumps({"out": str(DST), "nodes": len(api), "slots": len(slots)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
