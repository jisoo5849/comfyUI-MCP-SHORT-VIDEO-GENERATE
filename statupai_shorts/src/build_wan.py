# -*- coding: utf-8 -*-
"""Wan 2.2 I2V 14B (4-step lightx2v) version of one short: one clip per scene from the chosen pictures, no sound.
usage: python build_wan.py <id> <out_api.json> [end_idx]
Clips are 16 fps and a little longer than the 24 fps scene (frames 4n+1); wan_story.py blends them to 24 fps and trims."""
import json, math, re, sys
import lib, templates as TP
sid, out = int(sys.argv[1]), sys.argv[2]
endm = int(sys.argv[3]) if len(sys.argv) > 3 else sid % 3
spec = [s for s in lib.all_specs() if s[0] == sid][0]
movs = [mov for _, mov in lib.scene_prompts(spec)] + [TP.END_VIDEO]
movs = [re.sub(r"\s*Sound:.*$", "", m.strip()) for m in movs]           # Wan makes no sound: drop the sound sentence
files = [f"sf67_s{sid:02d}_k{k}.png" for k in range(1, 6)] + [f"sf67_end{endm}.png"]
FR16 = [4 * math.ceil((f / 24 * 16 - 1) / 4) + 1 for f in TP.FRAMES]   # 16 fps frames covering each 24 fps scene
NEG = ("色调艳丽，过曝，静态，细节模糊不清，字幕，风格，作品，画作，画面，静止，整体发灰，最差质量，低质量，JPEG压缩残留，丑陋的，残缺的，"
       "camera movement, zoom, new text, changing letters, distorted text")
wf = {}
def node(nid, cls, title, **inputs): wf[str(nid)] = {"class_type": cls, "inputs": inputs, "_meta": {"title": title}}
def L(n, s=0): return [str(n), s]
node(1, "UNETLoader", "Wan 2.2 I2V 고노이즈", unet_name="wan2.2_i2v_high_noise_14B_fp8_scaled.safetensors", weight_dtype="default")
node(2, "UNETLoader", "Wan 2.2 I2V 저노이즈", unet_name="wan2.2_i2v_low_noise_14B_fp8_scaled.safetensors", weight_dtype="default")
node(3, "LoraLoaderModelOnly", "4스텝 LoRA (고)", model=L(1), lora_name="wan2.2_i2v_lightx2v_4steps_lora_v1_high_noise.safetensors", strength_model=1.0)
node(4, "LoraLoaderModelOnly", "4스텝 LoRA (저)", model=L(2), lora_name="wan2.2_i2v_lightx2v_4steps_lora_v1_low_noise.safetensors", strength_model=1.0)
node(5, "ModelSamplingSD3", "shift 5 (고)", model=L(3), shift=5.0)
node(6, "ModelSamplingSD3", "shift 5 (저)", model=L(4), shift=5.0)
node(7, "CLIPLoader", "글 인코더 umt5", clip_name="umt5_xxl_fp8_e4m3fn_scaled.safetensors", type="wan", device="default")
node(8, "VAELoader", "Wan VAE", vae_name="wan_2.1_vae.safetensors")
node(9, "CLIPTextEncode", "부정 글", text=NEG, clip=L(7))
for k, (mov, img, n16) in enumerate(zip(movs, files, FR16), start=1):
    b = 100 * k; lab = f"장면{k}"
    node(b + 1, "LoadImage", f"{lab}: 고른 그림", image=img)
    node(b + 2, "CLIPTextEncode", f"{lab}: 움직임 글", text=mov, clip=L(7))
    node(b + 3, "WanImageToVideo", f"{lab}: 첫 프레임 → 영상 판", positive=L(b + 2), negative=L(9), vae=L(8),
         width=704, height=1280, length=n16, batch_size=1, start_image=L(b + 1))
    seed = 20261207 + sid * 10 + k
    node(b + 4, "KSamplerAdvanced", f"{lab}: 고노이즈 2스텝", model=L(5), add_noise="enable", noise_seed=seed, steps=4, cfg=1.0,
         sampler_name="euler", scheduler="simple", positive=L(b + 3, 0), negative=L(b + 3, 1), latent_image=L(b + 3, 2),
         start_at_step=0, end_at_step=2, return_with_leftover_noise="enable")
    node(b + 5, "KSamplerAdvanced", f"{lab}: 저노이즈 2스텝", model=L(6), add_noise="disable", noise_seed=0, steps=4, cfg=1.0,
         sampler_name="euler", scheduler="simple", positive=L(b + 3, 0), negative=L(b + 3, 1), latent_image=L(b + 4),
         start_at_step=2, end_at_step=10000, return_with_leftover_noise="disable")
    node(b + 6, "VAEDecode", f"{lab}: 프레임 풀기", samples=L(b + 5), vae=L(8))
    node(b + 7, "CreateVideo", f"{lab}: 영상 (16fps)", images=L(b + 6), fps=16.0)
    node(b + 8, "SaveVideo", f"{lab}: 저장", video=L(b + 7), filename_prefix=f"sf67wan/s{sid:02d}/scene{k}", format="auto", **{"format.codec": "auto"})
json.dump(wf, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("nodes", len(wf), "frames16", FR16, "sec", [round(f / 16, 3) for f in FR16], "need", [round(f / 24, 3) for f in TP.FRAMES])
for m in movs: print(" -", m[-160:])
