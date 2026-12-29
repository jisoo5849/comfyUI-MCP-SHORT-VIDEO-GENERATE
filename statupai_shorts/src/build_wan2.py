# -*- coding: utf-8 -*-
"""Wan trial 2 for one short (default 01): two variants in one job, 4-step lightx2v path, 704x1280, 16 fps.
A: Wan-specific prompt (picture unchanged, lower half stays empty, only light moves), 81 frames per scene (Wan's trained length)
B: A + the same picture as the last frame (WanFirstLastFrameToVideo), so the clip has to come back to the original
Scene 6 (Elixir card) is made once (I2V, 17 frames) and shared.  usage: build_wan2.py <id> <out.json>"""
import json, re, sys
import templates as TP
sid, out = int(sys.argv[1]), sys.argv[2]
endm = sid % 3
BASE = ("A clean flat blueprint infographic on dark navy blue grid paper, shown exactly as in the first frame. The camera is "
        "locked and completely still. Every title, label, box, icon and line stays exactly as it is, sharp and unchanged; "
        "nothing is added, removed, redrawn or rewritten. The lower half of the picture stays plain empty dark navy grid "
        "paper with nothing in it. Only soft light moves: ")
MOTION = {1: {1: "the hands of the two stopwatches turn slowly and the green check mark pulses gently brighter.",
              2: "small glowing cyan dots of light travel along the existing arrows between the three boxes.",
              3: "small glowing dots of light run along the four circuit wires, the gate boxes flash softly, and the bars of the chart glow gently.",
              4: "small glowing cyan dots of light move down the short arrows from the top box to the bottom box.",
              5: "a soft thin line of light sweeps slowly down the document page."}}[sid]
END = re.sub(r"\s*Sound:.*$", "", TP.END_VIDEO.strip())
NEG = "色调艳丽，过曝，细节模糊不清，字幕，最差质量，低质量，JPEG压缩残留，new text, extra boxes, garbled letters, camera movement, zoom"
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
node(9, "CLIPTextEncode", "부정 글 (cfg 1 이라 계산 안 됨)", text=NEG, clip=L(7))
jobs = [(v, k) for v in ("A", "B") for k in range(1, 6)] + [("A", 6)]
for i, (v, k) in enumerate(jobs, start=1):
    b = 100 * i; lab = f"{v}안 장면{k}"
    img = f"sf67_s{sid:02d}_k{k}.png" if k <= 5 else f"sf67_end{endm}.png"
    text, n16 = (BASE + MOTION[k], 81) if k <= 5 else (END, 17)
    node(b + 1, "LoadImage", f"{lab}: 고른 그림", image=img)
    node(b + 2, "CLIPTextEncode", f"{lab}: 움직임 글", text=text, clip=L(7))
    if v == "B":
        node(b + 3, "WanFirstLastFrameToVideo", f"{lab}: 첫·끝 프레임 같은 그림", positive=L(b + 2), negative=L(9), vae=L(8),
             width=704, height=1280, length=n16, batch_size=1, start_image=L(b + 1), end_image=L(b + 1))
    else:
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
    node(b + 8, "SaveVideo", f"{lab}: 저장", video=L(b + 7), filename_prefix=f"sf67wan2/s{sid:02d}/{v}_scene{k}", format="auto", **{"format.codec": "auto"})
json.dump(wf, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("nodes", len(wf), "clips", len(jobs), "frames16", sum(81 if k <= 5 else 17 for _, k in jobs))
print(BASE + MOTION[1])
