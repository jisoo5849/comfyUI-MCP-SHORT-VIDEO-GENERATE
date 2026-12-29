# -*- coding: utf-8 -*-
"""usage: python make_seedtest.py <first_id> <last_id> <out.json> [--endings] [--only id:k,id:k ...] [--seeds 3] [--base 0]"""
import json, sys
import lib, templates as TP
a, b, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
args = sys.argv[4:]
endings = "--endings" in args
only = None
if "--only" in args:
    only = set(tuple(map(int, x.split(":"))) for x in args[args.index("--only") + 1].split(","))
nseeds = int(args[args.index("--seeds") + 1]) if "--seeds" in args else 3
base = int(args[args.index("--base") + 1]) if "--base" in args else 0
api = {
 "401": {"class_type": "UNETLoader", "inputs": {"unet_name": "z_image_turbo_int8_convrot.safetensors", "weight_dtype": "default"}},
 "402": {"class_type": "CLIPLoader", "inputs": {"clip_name": "qwen_3_4b_fp8_mixed.safetensors", "type": "lumina2", "device": "default"}},
 "403": {"class_type": "VAELoader", "inputs": {"vae_name": "ae.safetensors"}},
 "404": {"class_type": "ModelSamplingAuraFlow", "inputs": {"model": ["401", 0], "shift": 3.0}},
 "407": {"class_type": "EmptySD3LatentImage", "inputs": {"width": 704, "height": 1280, "batch_size": 1}},
}
nid = 1000
def add(prompt, seeds, prefix):
    global nid
    enc, zo = str(nid), str(nid + 1)
    api[enc] = {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["402", 0]}}
    api[zo] = {"class_type": "ConditioningZeroOut", "inputs": {"conditioning": [enc, 0]}}
    i = nid + 2
    for j, sd in seeds:
        api[str(i)] = {"class_type": "KSampler", "inputs": {"model": ["404", 0], "seed": sd, "steps": 8, "cfg": 1.0,
            "sampler_name": "res_multistep", "scheduler": "simple", "positive": [enc, 0], "negative": [zo, 0], "latent_image": ["407", 0], "denoise": 1.0}}
        api[str(i + 1)] = {"class_type": "VAEDecode", "inputs": {"samples": [str(i), 0], "vae": ["403", 0]}}
        api[str(i + 2)] = {"class_type": "SaveImage", "inputs": {"images": [str(i + 1), 0], "filename_prefix": f"{prefix}_j{j}"}}
        i += 3
    nid = i + 10
n = 0
for spec in lib.all_specs():
    sid = spec[0]
    if not (a <= sid <= b): continue
    for k, (img, mov) in enumerate(lib.scene_prompts(spec), start=1):
        if only and (sid, k) not in only: continue
        seeds = [(base + j, 20270000 + sid * 1000 + k * 100 + base + j) for j in range(nseeds)]
        add(img, seeds, f"sf67/s{sid:02d}_k{k}"); n += len(seeds)
if endings:
    for m, motif in enumerate(TP.END_MOTIFS):
        add(TP.ENDINGS[0].format(motif=motif), [(j, 20279000 + m * 10 + j) for j in range(2)], f"sf67/end{m}"); n += 2
json.dump(api, open(out, "w", encoding="utf-8"), ensure_ascii=False)
print("images", n, "nodes", len(api))
