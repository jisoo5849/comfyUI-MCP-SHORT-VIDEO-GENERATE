# Brief: scene and motion prompts for one episode (user9 batch, 2026-12-20)

You write the per-cut image/video prompts for ONE episode of a vertical explainer short (Korean voice + Korean subtitles). The subtitles are fixed and must never change. Your job is only the scene and motion text for each cut.

## Inputs
- D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/user9/subs.json → key "<id>": "title" and "subs". Each item in "subs" is one cut's on-screen subtitle, and " / " marks the line break. Never retype these: load them in code and copy them byte-for-byte.
- D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/user9/styles.json → key "<id>": "concept" and "image_style". Copy image_style exactly. The art style differs per episode. Only episodes whose image_style starts with "Claymation" are clay. Every other episode must not use the words clay or plasticine anywhere; the checker rejects them.
- Format example from another episode in a different style: C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_user3_en/u02.json and its Korean twin C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_user3/u02.json.

## Output
Write both files as UTF-8 JSON (ensure_ascii=False, indent=1).
1. C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_user9_en/<id>.json = {"title", "image_style", "cuts": [{"subtitle", "scene", "motion"}, ...]}. Scene and motion are in English, with one entry per subtitle in the same order.
2. C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_user9/<id>.json uses the same title, image_style and subtitles. Its scene (≤130 chars) and motion (≤80 chars) are short Korean summaries of the English ones.

Build both files with a Python script you write using the Write tool at C:/Users/shj04/AppData/Local/Temp/claude/s/928896886257/scratchpad/user9/make_<id>.py. The script loads subs.json and styles.json and zips in your scene and motion lists. Do not put Python in Bash heredocs, because they mangle backslashes.

Run Python as: /c/Users/shj04/miniconda3/envs/sec_env/python.exe -X utf8 <file>

Then run the checker:
/c/Users/shj04/miniconda3/envs/sec_env/python.exe -X utf8 D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/user9/check_user9.py <id> --mark

Fix the plan until the checker reports 0 errors. At 0 errors it writes ready/<id>.ok, and that file starts generation, so finish promptly. Reduce warnings where reasonable. Do not touch any other file.

## How the prompts are used
Each cut becomes one still image (Qwen-Image, 4 steps, 736x1312 vertical; the negative prompt has no effect). The still then becomes a few-second image-to-video clip (Wan 2.2, 4 steps) while the voice reads the subtitle. Subtitles cover the lower third of the frame, so the main subject sits in the upper middle.

## Scene rules (English)
- **Length:** 250–450 characters. Every scene ends exactly with: No numbers, letters, or labels anywhere.
- **Concrete and drawable:** name the objects, materials and colors that fit the style, their positions (left/right/middle, upper middle) and the lighting.
- **Match the voice:** show the plain meaning of that cut's subtitle, so what the viewer hears matches what they see. When a sentence spans several cuts, continue the same visual idea across those cuts.
- **Consistency:** stay inside the episode's concept world. Describe recurring characters and props with identical words every time, so the episode looks continuous.
- **Variety:** vary framing (wide/close) and arrangement so the cuts are not identical.
- **No humans:** no people and no human body parts (no hands, fingers or faces). If a character is needed, use a cute animal character described identically each time. Objects rest on surfaces and are never held. Historical people appear as an animal character with a distinguishing prop, or as symbolic objects.
- **No text anywhere:** no writing, titled books, signs, numbers, formulas or labeled charts. Screens may appear only blank and softly glowing.
- **Avoid what the video model breaks:**
  - No candles, flames, fire or smoke. Episode v06 may show a warm glow coming from behind a rock, but no visible flame.
  - No glowing rods, tubes, bars or cylinders, and no pointed light beams (they turn into candles).
  - No pouring liquids.
  - No crowds of tiny repeated items (at most 6 of a thing).
  - No mirrors.
- **Product cuts** (any cut whose subtitle names StatUP AI, StatUpAI or StatUp AI): use exactly this phrase: a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it. In clay episodes, write "rounded white clay analysis box" instead. If the line mentions a PC, computer, platform or research, add a small desktop computer with a blank softly glowing screen beside the box.
- **Grounded quantum visuals:**
  - Qubit: a transparent glass sphere with a small golden arrow inside.
  - Superposition: one object showing two mixed colors, or balanced on its edge.
  - Measurement or observing: a lid lifting, or a small brass magnifier resting nearby.
  - Probability: a small chart of rounded blocks with no labels, or piles of tokens.
  - Interference: two sets of water ripples overlapping.
  - Entanglement: two matching spheres joined by a thin glowing thread (a thread, never a rod).
  - Ordinary computer: a small desktop computer with a blank softly glowing screen.

## Motion rules (English)
- At most 260 characters, beginning exactly with: The camera remains locked off.
- One or two gentle movements of things already in the image: a lid lifts slightly, a coin rocks, ripples spread, a tail sways, light pulses softly.
- Include the sentence "Nothing enters the frame." and end with "then everything holds still." (or close to it).
- No camera moves, no new objects appearing, no morphing and no hands.

Return only one short line: the checker's final result (cuts, errors, warnings).
