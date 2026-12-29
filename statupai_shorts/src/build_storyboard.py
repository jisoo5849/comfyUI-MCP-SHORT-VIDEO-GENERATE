# -*- coding: utf-8 -*-
"""Storyboard short-form: one Z-Image keyframe per scene (diagram with crisp labels) -> short LTX-2.5 I2V clip
per scene -> hard-cut join -> ACE-Step music under it -> 720x1280 MP4.

usage: python build_storyboard.py <scenes.json> [out.json]
scenes.json: {"music": "...", "scenes": [{"frames": 97, "image": "...", "video": "..."}, ...]}
"""
import json
import sys

SCN = json.load(open(sys.argv[1], encoding="utf-8"))
OUT = sys.argv[2] if len(sys.argv) > 2 else "storyboard_api.json"
PFX = SCN.get("prefix", "storyboard")
NEG = "blurry text, misspelled words, watermark, cartoon, childish, ugly"
wf = {}


def node(nid, cls, title, **inputs):
    wf[str(nid)] = {"class_type": cls, "inputs": inputs, "_meta": {"title": title}}


def L(nid, slot=0):
    return [str(nid), slot]


# ---- inputs / math ----
node(104, "PrimitiveStringMultiline", "배경음악 스타일 (ACE-Step)", value=SCN["music"])
node(108, "PrimitiveInt", "초당 프레임 (fps, 24 고정 권장)", value=24)
node(109, "PrimitiveInt", "시드", value=20261207)
node(110, "PrimitiveBoolean", "영상 글 자동 보강", value=False)
node(111, "PrimitiveInt", "배경음악 크기 (dB)", value=-12)
node(112, "ResolutionSelector", "화면 비율·크기 (9:16 세로)",
     aspect_ratio="9:16 (Portrait Widescreen)", megapixels=0.9, multiple=64)
node(203, "ComfyMathExpression", "계산: 1단계 너비 (절반)", expression="a / 2", **{"values.a": L(112, 0)})
node(204, "ComfyMathExpression", "계산: 1단계 높이 (절반)", expression="a / 2", **{"values.a": L(112, 1)})
node(205, "ComfyMathExpression", "계산: fps (실수)", expression="a", **{"values.a": L(108)})
node(211, "ComfyMathExpression", "계산: 최종 너비 (정확한 9:16)", expression="round(a * 9 / 32) * 2",
     **{"values.a": L(112, 1)})

# ---- shared models ----
node(301, "UNETLoader", "LTX-2.5 영상 모델", unet_name="ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors",
     weight_dtype="default")
node(302, "VAELoader", "LTX-2.5 영상 VAE", vae_name="ltx-2.5-video-vae-bf16.safetensors")
node(303, "VAELoader", "LTX-2.5 소리 VAE", vae_name="ltx-2.5-audio-vae-bf16.safetensors")
node(304, "CLIPLoader", "LTX-2.5 글 인코더", clip_name="gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors",
     type="ltxv", device="default")
node(305, "CLIPLoader", "영상 글 보강 모델", clip_name="gemma4_e2b_it_int8_convrot.safetensors", type="ltxv",
     device="default")
node(306, "LatentUpscaleModelLoader", "LTX-2.5 2배 업스케일러",
     model_name="ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors")
node(307, "KSamplerSelect", "샘플러", sampler_name="euler_ancestral")
node(309, "ManualSigmas", "1단계 시그마", sigmas="1.0, 0.99375, 0.9875, 0.98125, 0.975, 0.909375, 0.725, 0.421875, 0.0")
node(310, "ManualSigmas", "2단계 시그마", sigmas="0.85, 0.7250, 0.4219, 0.0")
node(311, "CLIPTextEncode", "부정 글", text=NEG, clip=L(304))
node(312, "RandomNoise", "2단계 노이즈 (고정 42)", noise_seed=42)
node(401, "UNETLoader", "Z-Image Turbo 모델", unet_name="z_image_turbo_int8_convrot.safetensors", weight_dtype="default")
node(402, "CLIPLoader", "Z-Image 글 인코더", clip_name="qwen_3_4b_fp8_mixed.safetensors", type="lumina2", device="default")
node(403, "VAELoader", "Z-Image VAE", vae_name="ae.safetensors")
node(404, "ModelSamplingAuraFlow", "Z-Image 샘플링 (shift 3)", model=L(401), shift=3.0)
node(407, "EmptySD3LatentImage", "장면 그림 빈 판 (9:16)", width=L(112, 0), height=L(112, 1), batch_size=1)


def ltx_part(b, label, start_image, prompt_node, frames_node, seed_link):
    node(b + 1, "ResizeImageMaskNode", f"{label}: 시작 그림 크기 맞춤", input=start_image,
         resize_type="scale longer dimension", **{"resize_type.longer_size": 1536}, scale_method="lanczos")
    node(b + 2, "LTXVPreprocess", f"{label}: 시작 그림 전처리", image=L(b + 1), img_compression=18)
    node(b + 3, "TextGenerateLTX2Prompt", f"{label}: 영상 글 자동 보강", clip=L(305), prompt=L(prompt_node),
         max_length=600, image=L(b + 2), sampling_mode="on",
         **{"sampling_mode.temperature": 0.7, "sampling_mode.top_k": 64, "sampling_mode.top_p": 0.95,
            "sampling_mode.min_p": 0.05, "sampling_mode.repetition_penalty": 1.15,
            "sampling_mode.seed": 0, "sampling_mode.presence_penalty": 0.0},
         thinking=False, use_default_template=True, mtp="auto")
    node(b + 4, "ComfySwitchNode", f"{label}: 보강/원래 글", switch=L(110), on_false=L(prompt_node), on_true=L(b + 3))
    node(b + 6, "CLIPTextEncode", f"{label}: 영상 글 인코딩", text=L(b + 4), clip=L(304))
    node(b + 7, "LTXVConditioning", f"{label}: fps 조건", positive=L(b + 6), negative=L(311), frame_rate=L(205, 0))
    node(b + 8, "EmptyLTXVLatentVideo", f"{label}: 빈 영상", width=L(203, 1), height=L(204, 1),
         length=L(frames_node, 1), batch_size=1)
    node(b + 9, "LTXVImgToVideoInplace", f"{label}: 1단계 첫 프레임", vae=L(302), image=L(b + 2), latent=L(b + 8),
         strength=1.0, bypass=False)
    node(b + 10, "LTXVEmptyLatentAudio", f"{label}: 빈 소리", frames_number=L(frames_node, 1), frame_rate=L(108),
         batch_size=1, audio_vae=L(303))
    node(b + 11, "LTXVConcatAVLatent", f"{label}: 영상+소리 (1단계)", video_latent=L(b + 9), audio_latent=L(b + 10))
    node(b + 12, "RandomNoise", f"{label}: 1단계 노이즈", noise_seed=seed_link)
    node(b + 13, "LTXVDualCFGGuider", f"{label}: 가이더", model=L(301), positive=L(b + 7, 0), negative=L(b + 7, 1),
         video_cfg=1.0, audio_cfg=1.0)
    node(b + 14, "SamplerCustomAdvanced", f"{label}: 1단계 생성", noise=L(b + 12), guider=L(b + 13), sampler=L(307),
         sigmas=L(309), latent_image=L(b + 11))
    node(b + 15, "LTXVSeparateAVLatent", f"{label}: 나누기 (1단계)", av_latent=L(b + 14, 0))
    node(b + 16, "LTXVLatentUpsampler", f"{label}: 2배 업스케일", samples=L(b + 15, 0), upscale_model=L(306), vae=L(302))
    node(b + 17, "LTXVImgToVideoInplace", f"{label}: 2단계 첫 프레임", vae=L(302), image=L(b + 2), latent=L(b + 16),
         strength=1.0, bypass=False)
    node(b + 18, "LTXVConcatAVLatent", f"{label}: 영상+소리 (2단계)", video_latent=L(b + 17), audio_latent=L(b + 15, 1))
    node(b + 19, "SamplerCustomAdvanced", f"{label}: 2단계 다듬기", noise=L(312), guider=L(b + 13), sampler=L(307),
         sigmas=L(310), latent_image=L(b + 18))
    node(b + 20, "LTXVSeparateAVLatent", f"{label}: 나누기 (2단계)", av_latent=L(b + 19, 0))
    node(b + 21, "VAEDecodeTiled", f"{label}: 프레임 풀기", samples=L(b + 20, 0), vae=L(302), tile_size=512, overlap=64,
         temporal_size=64, temporal_overlap=16)
    node(b + 22, "LTXVAudioVAEDecode", f"{label}: 소리 풀기", samples=L(b + 20, 1), audio_vae=L(303))
    return b + 21, b + 22


frames_nodes, audio_nodes, total = [], [], 0
for k, sc in enumerate(SCN["scenes"], start=1):
    b = 1000 * k
    lab = f"장면{k}"
    assert (sc["frames"] - 1) % 8 == 0
    total += sc["frames"]
    node(b + 52, "PrimitiveStringMultiline", f"{lab}: 움직임 글 (LTX)", value=sc["video"])
    node(b + 53, "PrimitiveInt", f"{lab}: 프레임 수 (8n+1)", value=sc["frames"])
    node(b + 54, "ComfyMathExpression", f"{lab}: 프레임 수 (정수)", expression="a", **{"values.a": L(b + 53)})
    node(b + 55, "ComfyMathExpression", f"{lab}: 시드", expression=f"a + {sc.get('seed_offset', k)}", **{"values.a": L(109)})
    if sc.get("image_file"):
        node(b + 59, "LoadImage", f"{lab}: 고른 장면 그림 불러오기", image=sc["image_file"])
    else:
        node(b + 51, "PrimitiveStringMultiline", f"{lab}: 그림 글 (Z-Image)", value=sc["image"])
        node(b + 56, "CLIPTextEncode", f"{lab}: 그림 글 인코딩", text=L(b + 51), clip=L(402))
        node(b + 57, "ConditioningZeroOut", f"{lab}: 그림 부정 (비움)", conditioning=L(b + 56))
        node(b + 58, "KSampler", f"{lab}: 그림 그리기", model=L(404), seed=L(b + 55, 1), steps=8, cfg=1.0,
             sampler_name="res_multistep", scheduler="simple", positive=L(b + 56), negative=L(b + 57),
             latent_image=L(407), denoise=1.0)
        node(b + 59, "VAEDecode", f"{lab}: 그림 완성", samples=L(b + 58), vae=L(403))
        node(b + 60, "SaveImage", f"{lab}: 그림 저장", images=L(b + 59), filename_prefix=f"{PFX}/scene{k}")
    fr, au = ltx_part(b + 100, lab, L(b + 59), b + 52, b + 54, L(b + 55, 1))
    frames_nodes.append(fr)
    audio_nodes.append(au)

# ---- join ----
node(702, "BatchImagesNode", "장면 프레임 이어 붙이기 (컷)",
     **{f"images.image{i}": L(fr) for i, fr in enumerate(frames_nodes)})
prev = audio_nodes[0]
for i, au in enumerate(audio_nodes[1:], start=1):
    node(720 + i, "AudioConcat", f"효과음 잇기 {i}", audio1=L(prev), audio2=L(au), direction="after")
    prev = 720 + i
node(707, "ImageScale", "정확한 9:16 (720x1280)", image=L(702), upscale_method="bicubic", width=L(211, 1),
     height=L(112, 1), crop="center")
secs = total / 24.0
names = "abcdefghijklmnopqrstuvwxyz"[:len(frames_nodes)]
fps_name = "abcdefghijklmnopqrstuvwxyz"[len(frames_nodes)]
vals = {f"values.{n}": L(1000 * (i + 1) + 53) for i, n in enumerate(names)}
vals[f"values.{fps_name}"] = L(108)
node(206, "ComfyMathExpression", "계산: 완성 길이 (초) = 장면 프레임 합 / fps", expression="(" + " + ".join(names) + ") / " + fps_name, **vals)
node(212, "ComfyMathExpression", "음악 곡 길이 (영상+10초)", expression="round(a) + 10", **{"values.a": L(206, 0)})

# ---- music ----
node(801, "UNETLoader", "ACE-Step 1.5 XL Turbo", unet_name="acestep_v1.5_xl_turbo_bf16.safetensors", weight_dtype="default")
node(802, "ModelSamplingAuraFlow", "음악 샘플링", model=L(801), shift=3.0)
node(803, "DualCLIPLoader", "음악 글 인코더", clip_name1="qwen_0.6b_ace15.safetensors",
     clip_name2="qwen_4b_ace15.safetensors", type="ace", device="default")
node(804, "VAELoader", "음악 VAE", vae_name="ace_1.5_vae.safetensors")
node(805, "TextEncodeAceStepAudio1.5", "음악 글 인코딩", clip=L(803), tags=L(104), lyrics="[Instrumental]", seed=L(109),
     bpm=100, duration=L(212, 0), timesignature="4", language="en", keyscale="D major", generate_audio_codes=True,
     cfg_scale=2.0, temperature=0.85, top_p=0.9, top_k=0, min_p=0.0)
node(806, "EmptyAceStep1.5LatentAudio", "빈 음악", seconds=L(212, 0), batch_size=1)
node(807, "ConditioningZeroOut", "음악 부정", conditioning=L(805))
node(808, "KSampler", "음악 만들기", model=L(802), seed=L(109), steps=8, cfg=1.0, sampler_name="euler",
     scheduler="simple", positive=L(805), negative=L(807), latent_image=L(806), denoise=1.0)
node(809, "VAEDecodeAudio", "음악 풀기", samples=L(808), vae=L(804))
node(810, "SaveAudioAdvanced", "배경음악 저장", audio=L(809), filename_prefix=f"{PFX}/music", format="mp3",
     **{"format.quality": "V0"})
node(811, "AudioAdjustVolume", "배경음악 크기", audio=L(809), volume=L(111))
node(812, "TrimAudioDuration", "배경음악을 영상 길이로", audio=L(811), start_index=0.0, duration=L(206, 0))
node(901, "AudioMerge", "배경음악 + 효과음 (음악 길이 기준)", audio1=L(812), audio2=L(prev), merge_method="add")
node(902, "CreateVideo", "영상 만들기", images=L(707), fps=L(205, 0), audio=L(901))
node(903, "SaveVideo", "영상 저장", video=L(902), filename_prefix=f"{PFX}/story", format="auto",
     **{"format.codec": "auto"})

if all(sc.get("image_file") for sc in SCN["scenes"]):
    for nid in ("401", "402", "403", "404", "407"):
        wf.pop(nid, None)
json.dump(wf, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("nodes", len(wf), "frames", total, "seconds", round(secs, 3))
