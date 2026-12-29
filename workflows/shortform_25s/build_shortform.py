# -*- coding: utf-8 -*-
"""Build the 25-second vertical short-form workflow (ComfyUI API format).

Pipeline: Z-Image Turbo first frame -> LTX-2.5 I2V part A (video+audio)
-> LTX-2.5 I2V part B continuing from A's last frame -> join frames/audio
-> ACE-Step 1.5 XL Turbo background music -> mix -> optional title -> MP4.
"""
import json
import os
import sys

OUT = sys.argv[1] if len(sys.argv) > 1 else "shortform_25s_api.json"

IMG_PROMPT = (
    "Vertical 9:16 photo, warm small neighborhood bakery at early morning. A young baker in a cream "
    "apron and white cap stands at an open deck oven, both hands in thick oven mitts holding a steel "
    "tray of golden, flaky croissants just pulled out. Soft steam rises from the pastries. Warm tungsten "
    "light from the oven glows on her face, morning sunlight through the shop window behind her, wooden "
    "shelves with bread loaves, shallow depth of field, realistic photo, natural skin texture, 35mm lens, "
    "medium shot from chest up, she looks down at the tray with a calm smile."
)

A_PROMPT = (
    "Use the provided start image as the first frame. Vertical 9:16 short-form video, warm bakery at dawn. "
    "Shot 1: the baker slowly lifts the steel tray of golden croissants out of the oven toward the camera, "
    "steam curling up from the pastries, oven glow flickering on her face, the camera pushes in gently. "
    "Cut to shot 2: an extreme close-up of the croissants on the tray, flaky layers glistening with butter, "
    "a light dusting of flour drifting through the warm light, tiny crackling sounds as the pastry cools. "
    "Cut to shot 3: a medium shot of the baker setting the tray down on a wooden counter, she wipes her "
    "hands on her apron and looks at the croissants with a satisfied smile. "
    "Sound: soft oven hum, crackling pastry, a quiet morning street outside, no music. No text, no black frames."
)

B_PROMPT = (
    "Use the provided start frames as the beginning and continue the same scene with the same baker, "
    "the same bakery and the same warm morning light. Vertical 9:16 short-form video. "
    "Shot 1, continuing the same medium shot at the wooden counter: the baker picks up one warm croissant "
    "and slowly tears it open, the flaky layers crackle and steam escapes from the soft inside, the camera "
    "pushes in slowly toward her hands. "
    "Cut to shot 2: a medium close-up of the baker taking a small bite, she closes her eyes for a moment, "
    "then looks into the camera and smiles warmly. "
    "Cut to shot 3: a slow pull-back revealing the whole cozy bakery counter full of fresh bread as morning "
    "sunlight fills the shop. "
    "Sound: crunchy pastry tearing, a soft happy sigh, gentle morning ambience, no music. No text, no black frames."
)

MUSIC_TAGS = (
    "warm lo-fi acoustic, soft upbeat morning cafe music, gentle acoustic guitar, light brushed drums, "
    "mellow electric piano, cozy and bright, instrumental, short-form background music"
)

NEG = "pc game, console game, video game, cartoon, childish, ugly"

wf = {}


def node(nid, cls, title, **inputs):
    wf[str(nid)] = {"class_type": cls, "inputs": inputs, "_meta": {"title": title}}


def L(nid, slot=0):
    return [str(nid), slot]


# ---------------- 1xx: 입력 (inputs) ----------------
node(101, "PrimitiveStringMultiline", "① 첫 장면 그림 설명 (Z-Image)", value=IMG_PROMPT)
node(102, "PrimitiveStringMultiline", "② 앞부분 영상 글 (0~13초)", value=A_PROMPT)
node(103, "PrimitiveStringMultiline", "③ 뒷부분 영상 글 (13~25초)", value=B_PROMPT)
node(104, "PrimitiveStringMultiline", "④ 배경음악 스타일 (ACE-Step)", value=MUSIC_TAGS)
node(105, "PrimitiveStringMultiline", "⑤ 화면 위 제목 (영문·숫자만, 비우면 없음)", value="")
node(106, "PrimitiveInt", "앞부분 길이 (초, 20 이하)", value=13)
node(107, "PrimitiveInt", "뒷부분 길이 (초, 19 이하)", value=12)
node(108, "PrimitiveInt", "초당 프레임 (fps, 기본 24)", value=24)
node(109, "PrimitiveInt", "시드 (같은 값이면 같은 결과)", value=20261207)
node(110, "PrimitiveBoolean", "영상 글 자동 보강 (켜면 앞·뒤 각 1~2분 추가)", value=False)
node(111, "PrimitiveInt", "배경음악 크기 (dB, 0=원래 크기)", value=-12)
node(112, "ResolutionSelector", "화면 비율·크기 (9:16 세로)",
     aspect_ratio="9:16 (Portrait Widescreen)", megapixels=0.9, multiple=64)

# ---------------- 2xx: 계산 (math) ----------------
node(201, "ComfyMathExpression", "계산: 앞부분 프레임 수 (8n+1로 맞춤)", expression="floor(a * b / 8) * 8 + 1",
     **{"values.a": L(106), "values.b": L(108)})
node(202, "ComfyMathExpression", "계산: 뒷부분 프레임 수 (전체 길이에 맞춤, 겹치는 9프레임 포함)",
     expression="round(((a + b) * c - (d - 1)) / 8) * 8 + 9",
     **{"values.a": L(106), "values.b": L(107), "values.c": L(108), "values.d": L(201, 1)})
node(203, "ComfyMathExpression", "계산: 1단계 너비 (절반)", expression="a / 2", **{"values.a": L(112, 0)})
node(204, "ComfyMathExpression", "계산: 1단계 높이 (절반)", expression="a / 2", **{"values.a": L(112, 1)})
node(205, "ComfyMathExpression", "계산: fps (실수)", expression="a", **{"values.a": L(108)})
node(206, "ComfyMathExpression", "계산: 완성 영상 길이 (초) = 전체 프레임 / fps", expression="(a + b - 9) / c",
     **{"values.a": L(201, 1), "values.b": L(202, 1), "values.c": L(108)})
node(207, "ComfyMathExpression", "계산: 뒷부분 시드 (시드+1)", expression="a + 1", **{"values.a": L(109)})
node(208, "ComfyMathExpression", "계산: 앞부분 소리 길이 (마지막 프레임 시점 - 0.05초)", expression="(a - 1) / b - 0.05",
     **{"values.a": L(201, 1), "values.b": L(108)})
node(209, "ComfyMathExpression", "계산: 뒷부분에서 쓸 프레임 수 (겹친 9프레임 뺌)", expression="a - 9",
     **{"values.a": L(202, 1)})
node(210, "ComfyMathExpression", "계산: 뒷부분 소리 잘라낼 앞부분 (8프레임 길이 - 0.05초)", expression="8 / a - 0.05",
     **{"values.a": L(108)})
node(211, "ComfyMathExpression", "계산: 최종 너비 (높이에 맞춘 정확한 9:16)", expression="round(a * 9 / 32) * 2",
     **{"values.a": L(112, 1)})
node(212, "ComfyMathExpression", "계산: 음악 곡 길이 (영상+10초, 곡 끝 무음이 영상에 안 들어가게)", expression="round(a) + 10",
     **{"values.a": L(206, 0)})

# ---------------- 3xx: LTX-2.5 공용 모델 ----------------
node(301, "UNETLoader", "LTX-2.5 영상 모델 (22B distilled int8)",
     unet_name="ltx-2.5-22b-distilled-transformer-comfy-int8-convrot.safetensors", weight_dtype="default")
node(302, "VAELoader", "LTX-2.5 영상 VAE", vae_name="ltx-2.5-video-vae-bf16.safetensors")
node(303, "VAELoader", "LTX-2.5 소리 VAE", vae_name="ltx-2.5-audio-vae-bf16.safetensors")
node(304, "CLIPLoader", "LTX-2.5 글 인코더 (Gemma 4 12B)",
     clip_name="gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors", type="ltxv", device="default")
node(305, "CLIPLoader", "영상 글 보강 모델 (Gemma 4 E2B)",
     clip_name="gemma4_e2b_it_int8_convrot.safetensors", type="ltxv", device="default")
node(306, "LatentUpscaleModelLoader", "LTX-2.5 2배 업스케일러",
     model_name="ltx-2.5-latent-spatial-upscaler-x2-bf16-1.0.safetensors")
node(307, "KSamplerSelect", "샘플러 (euler_ancestral)", sampler_name="euler_ancestral")
node(309, "ManualSigmas", "1단계 시그마 (8스텝)",
     sigmas="1.0, 0.99375, 0.9875, 0.98125, 0.975, 0.909375, 0.725, 0.421875, 0.0")
node(310, "ManualSigmas", "2단계 시그마 (3스텝, 업스케일 다듬기)", sigmas="0.85, 0.7250, 0.4219, 0.0")
node(311, "CLIPTextEncode", "부정 글 (cfg 1이라 거의 영향 없음)", text=NEG, clip=L(304))
node(312, "RandomNoise", "2단계 노이즈 (고정 42)", noise_seed=42)

# ---------------- 4xx: 첫 장면 그림 (Z-Image Turbo) ----------------
node(401, "UNETLoader", "Z-Image Turbo 모델 (int8)",
     unet_name="z_image_turbo_int8_convrot.safetensors", weight_dtype="default")
node(402, "CLIPLoader", "Z-Image 글 인코더 (Qwen3 4B)",
     clip_name="qwen_3_4b_fp8_mixed.safetensors", type="lumina2", device="default")
node(403, "VAELoader", "Z-Image VAE", vae_name="ae.safetensors")
node(404, "ModelSamplingAuraFlow", "Z-Image 샘플링 (shift 3)", model=L(401), shift=3.0)
node(405, "CLIPTextEncode", "첫 장면 글 인코딩", text=L(101), clip=L(402))
node(406, "ConditioningZeroOut", "첫 장면 부정 (비움)", conditioning=L(405))
node(407, "EmptySD3LatentImage", "첫 장면 빈 그림 (9:16)", width=L(112, 0), height=L(112, 1), batch_size=1)
node(408, "KSampler", "첫 장면 그리기 (8스텝)", model=L(404), seed=L(109), steps=8, cfg=1.0,
     sampler_name="res_multistep", scheduler="simple", positive=L(405), negative=L(406),
     latent_image=L(407), denoise=1.0)
node(409, "VAEDecode", "첫 장면 그림 완성", samples=L(408), vae=L(403))
node(410, "SaveImage", "첫 장면 저장", images=L(409), filename_prefix="shortform/first_frame")


# ---------------- 5xx / 6xx: LTX-2.5 영상+소리 (앞부분 / 뒷부분) ----------------
def ltx_part(base, label, start_image, prompt_node, frames_node, seed_link, enhance_image=None):
    b = base
    node(b + 1, "ResizeImageMaskNode", f"{label}: 시작 그림 크기 맞춤 (긴 변 1536)",
         input=start_image, resize_type="scale longer dimension",
         **{"resize_type.longer_size": 1536}, scale_method="lanczos")
    node(b + 2, "LTXVPreprocess", f"{label}: 시작 그림 전처리", image=L(b + 1), img_compression=18)
    node(b + 3, "TextGenerateLTX2Prompt", f"{label}: 영상 글 자동 보강 (켰을 때만 실행)",
         clip=L(305), prompt=L(prompt_node), max_length=600,
         image=enhance_image if enhance_image is not None else L(b + 2),
         sampling_mode="on",
         **{"sampling_mode.temperature": 0.7, "sampling_mode.top_k": 64, "sampling_mode.top_p": 0.95,
            "sampling_mode.min_p": 0.05, "sampling_mode.repetition_penalty": 1.15,
            "sampling_mode.seed": 0, "sampling_mode.presence_penalty": 0.0},
         thinking=False, use_default_template=True, mtp="auto")
    node(b + 4, "ComfySwitchNode", f"{label}: 보강 글 / 원래 글 고르기",
         switch=L(110), on_false=L(prompt_node), on_true=L(b + 3))
    node(b + 5, "PreviewAny", f"{label}: 실제로 쓴 영상 글 보기", source=L(b + 4))
    node(b + 6, "CLIPTextEncode", f"{label}: 영상 글 인코딩", text=L(b + 4), clip=L(304))
    node(b + 7, "LTXVConditioning", f"{label}: fps 조건", positive=L(b + 6), negative=L(311),
         frame_rate=L(205, 0))
    node(b + 8, "EmptyLTXVLatentVideo", f"{label}: 빈 영상 (절반 크기)", width=L(203, 1), height=L(204, 1),
         length=L(frames_node, 1), batch_size=1)
    node(b + 9, "LTXVImgToVideoInplace", f"{label}: 1단계 첫 프레임 넣기 (0.7)", vae=L(302), image=L(b + 2),
         latent=L(b + 8), strength=0.7, bypass=False)
    node(b + 10, "LTXVEmptyLatentAudio", f"{label}: 빈 소리", frames_number=L(frames_node, 1),
         frame_rate=L(108), batch_size=1, audio_vae=L(303))
    node(b + 11, "LTXVConcatAVLatent", f"{label}: 영상+소리 묶기 (1단계)", video_latent=L(b + 9),
         audio_latent=L(b + 10))
    node(b + 12, "RandomNoise", f"{label}: 1단계 노이즈 (시드)", noise_seed=seed_link)
    node(b + 13, "LTXVDualCFGGuider", f"{label}: 가이더 (영상·소리 cfg 1)", model=L(301),
         positive=L(b + 7, 0), negative=L(b + 7, 1), video_cfg=1.0, audio_cfg=1.0)
    node(b + 14, "SamplerCustomAdvanced", f"{label}: 1단계 생성 (절반 크기)", noise=L(b + 12),
         guider=L(b + 13), sampler=L(307), sigmas=L(309), latent_image=L(b + 11))
    node(b + 15, "LTXVSeparateAVLatent", f"{label}: 영상/소리 나누기 (1단계)", av_latent=L(b + 14, 0))
    node(b + 16, "LTXVLatentUpsampler", f"{label}: 2배 업스케일", samples=L(b + 15, 0),
         upscale_model=L(306), vae=L(302))
    node(b + 17, "LTXVImgToVideoInplace", f"{label}: 2단계 첫 프레임 넣기 (1.0)", vae=L(302),
         image=L(b + 2), latent=L(b + 16), strength=1.0, bypass=False)
    node(b + 18, "LTXVConcatAVLatent", f"{label}: 영상+소리 묶기 (2단계)", video_latent=L(b + 17),
         audio_latent=L(b + 15, 1))
    node(b + 19, "SamplerCustomAdvanced", f"{label}: 2단계 다듬기 (원래 크기)", noise=L(312),
         guider=L(b + 13), sampler=L(307), sigmas=L(310), latent_image=L(b + 18))
    node(b + 20, "LTXVSeparateAVLatent", f"{label}: 영상/소리 나누기 (2단계)", av_latent=L(b + 19, 0))
    node(b + 21, "VAEDecodeTiled", f"{label}: 영상 프레임 풀기", samples=L(b + 20, 0), vae=L(302),
         tile_size=512, overlap=64, temporal_size=64, temporal_overlap=16)
    node(b + 22, "LTXVAudioVAEDecode", f"{label}: 소리 풀기", samples=L(b + 20, 1), audio_vae=L(303))
    return b + 21, b + 22  # frames node, audio node


A_FRAMES, A_AUDIO = ltx_part(500, "앞부분", L(409), 102, 201, L(109))

node(600, "ImageFromBatch", "앞부분 마지막 9프레임 꺼내기 (움직임 이어받기)", image=L(A_FRAMES),
     batch_index=-9, length=9)
node(623, "ImageFromBatch", "뒷부분: 글 보강용 대표 그림 (마지막 1장)", image=L(602), batch_index=-1, length=1)
B_FRAMES, B_AUDIO = ltx_part(600, "뒷부분", L(600), 103, 202, L(207, 1), enhance_image=L(623))

# ---------------- 7xx: 이어 붙이기 ----------------
node(701, "ImageFromBatch", "뒷부분 앞 9프레임 빼기 (앞부분 끝과 겹침)", image=L(B_FRAMES),
     batch_index=9, length=L(209, 1))
node(702, "BatchImagesNode", "앞부분 + 뒷부분 프레임 이어 붙이기",
     **{"images.image0": L(A_FRAMES), "images.image1": L(701)})
node(703, "TrimAudioDuration", "앞부분 소리를 마지막 프레임 시점까지 자르기", audio=L(A_AUDIO),
     start_index=0.0, duration=L(208, 0))
node(706, "TrimAudioDuration", "뒷부분 소리에서 겹친 앞 8프레임 길이 빼기", audio=L(B_AUDIO),
     start_index=L(210, 0), duration=60.0)
node(704, "AudioConcat", "앞부분 + 뒷부분 소리 이어 붙이기", audio1=L(703), audio2=L(706),
     direction="after")
node(707, "ImageScale", "정확한 9:16으로 맞추기 (기본 720x1280, 가운데 기준)", image=L(702),
     upscale_method="bicubic", width=L(211, 1), height=L(112, 1), crop="center")
node(705, "TextOverlay", "화면 위 제목 넣기 (비우면 그대로 통과)", images=L(707), text=L(105),
     font_size=4.5, color="#ffffff", position="top", align="center", outline=True)

# ---------------- 8xx: 배경음악 (ACE-Step 1.5 XL Turbo) ----------------
node(801, "UNETLoader", "ACE-Step 1.5 XL Turbo 음악 모델",
     unet_name="acestep_v1.5_xl_turbo_bf16.safetensors", weight_dtype="default")
node(802, "ModelSamplingAuraFlow", "음악 샘플링 (shift 3)", model=L(801), shift=3.0)
node(803, "DualCLIPLoader", "음악 글 인코더 (Qwen 0.6B + 4B)",
     clip_name1="qwen_0.6b_ace15.safetensors", clip_name2="qwen_4b_ace15.safetensors", type="ace",
     device="default")
node(804, "VAELoader", "음악 VAE", vae_name="ace_1.5_vae.safetensors")
node(805, "TextEncodeAceStepAudio1.5", "음악 글 인코딩 (가사 없음, 영상+10초)", clip=L(803), tags=L(104),
     lyrics="[Instrumental]", seed=L(109), bpm=100, duration=L(212, 0), timesignature="4",
     language="en", keyscale="D major", generate_audio_codes=True, cfg_scale=2.0, temperature=0.85,
     top_p=0.9, top_k=0, min_p=0.0)
node(806, "EmptyAceStep1.5LatentAudio", "빈 음악 (영상+10초, 섞을 때 영상 길이로 잘림)", seconds=L(212, 0), batch_size=1)
node(807, "ConditioningZeroOut", "음악 부정 (비움)", conditioning=L(805))
node(808, "KSampler", "음악 만들기 (8스텝)", model=L(802), seed=L(109), steps=8, cfg=1.0,
     sampler_name="euler", scheduler="simple", positive=L(805), negative=L(807), latent_image=L(806),
     denoise=1.0)
node(809, "VAEDecodeAudio", "음악 풀기", samples=L(808), vae=L(804))
node(810, "SaveAudioAdvanced", "배경음악 따로 저장 (mp3)", audio=L(809), filename_prefix="shortform/music",
     format="mp3", **{"format.quality": "V0"})
node(811, "AudioAdjustVolume", "배경음악 크기 조절", audio=L(809), volume=L(111))

# ---------------- 9xx: 합치기·저장 ----------------
node(901, "AudioMerge", "영상 소리 + 배경음악 섞기 (음악은 영상 길이로 잘림)", audio1=L(704), audio2=L(811), merge_method="add")
node(902, "CreateVideo", "영상 만들기 (프레임+소리)", images=L(705), fps=L(205, 0), audio=L(901))
node(903, "SaveVideo", "숏폼 영상 저장 (mp4)", video=L(902), filename_prefix="shortform/short_25s",
     format="auto", **{"format.codec": "auto"})

with open(OUT, "w", encoding="utf-8") as f:
    json.dump(wf, f, ensure_ascii=False, indent=1)
print("nodes:", len(wf), "->", os.path.abspath(OUT))
