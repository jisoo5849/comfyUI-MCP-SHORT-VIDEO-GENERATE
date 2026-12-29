# Brief: scene and motion prompts for StatUpAI promo shorts (ep30 batch, 2026-12-21)

You write the per-cut image/video prompts for vertical explainer shorts (Korean voice + Korean subtitles, about 45 seconds, 10 cuts). The subtitles are fixed and must never change. Your job is only the scene and motion text for each cut. This series continues EP.01 (already made). Same look, same rules.

## Inputs
- `D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30/subs.json` → key `"<id>"` (e02…e30): `"title"` and `"subs"` (10 items). Each item is one cut's on-screen subtitle; `" / "` marks the line break. Never retype these: load them in code and copy them byte-for-byte.
- `D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30/styles.json` → key `"<id>"`: `"concept"` and `"image_style"`. Copy image_style exactly (cinematic photorealistic 3D, the same for every episode).
- Idea source only: `C:/Users/shj04/Downloads/scripts_metadata_내레이션보완.csv` column `visual_hint` (Korean). These hints were written without the rules below; many break them (people, hands, text, charts with labels). Use the idea where it fits, otherwise invent a drawable scene.
- Finished example of this series in the same style: `C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_user9_en/v13.json` (EP.01) and its Korean twin `.../plans_user9/v13.json`. Match its level of concreteness and its tone.

## Output
Write both files as UTF-8 JSON (`ensure_ascii=False, indent=1`).
1. `C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_ep30_en/<id>.json` = `{"title", "image_style", "cuts": [{"subtitle", "scene", "motion"}, ...]}`. Scene and motion are in English, one entry per subtitle in the same order.
2. `C:/Users/shj04/Downloads/숏폼기초키트_v0.1/output/plans_ep30/<id>.json` uses the same title, image_style and subtitles. Its scene (≤130 chars) and motion (≤80 chars) are short Korean summaries of the English ones.

Build both files with a Python script you write with the Write tool at `D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30/make/make_<id>.py`. The script loads subs.json and styles.json and zips in your scene and motion lists. Do not put Python in Bash heredocs (they mangle backslashes).

Run Python as: `/c/Users/shj04/miniconda3/envs/sec_env/python.exe -X utf8 <file>`

Then run the checker:
`/c/Users/shj04/miniconda3/envs/sec_env/python.exe -X utf8 D:/Sam_261006/ComfyUI-MCP-/shortkit_batch/ep30/check_ep30.py <id> --mark`

Fix the plan until the checker reports 0 errors. At 0 errors it writes `ready/<id>.ok`, and that file starts generation, so finish each episode promptly and in the order you were given. Reduce warnings where reasonable (each warning word is a real risk; keep one only if the cut truly needs it). Do not touch any other file.

## How the prompts are used
Each cut becomes one still image (Qwen-Image, 4 steps, 736x1312 vertical; the negative prompt has no effect, so only write what you want to see). The still then becomes a few-second image-to-video clip (Wan 2.2, 4 steps) while the voice reads the subtitle. Subtitles cover the lower third of the frame, so the main subject sits in the upper middle. The scene sentence fixes the picture (same text → same picture); the motion sentence only drives the short movement.

## Scene rules (English)
- **Length:** 250–450 characters. Every scene ends exactly with: `No numbers, letters, or labels anywhere.`
- **Concrete and drawable:** name the objects, materials and colors that fit the photoreal style, their positions (left/right/middle, upper middle) and the lighting. Realistic modern settings: study, lab, data center, startup office, desk, workbench, night city seen through a window, etc.
- **Match the voice:** show the plain meaning of that cut's subtitle, so what the viewer hears matches what they see. When a sentence spans several cuts, continue the same visual idea across those cuts. The hook cuts (1–2) must make the episode's famous idea instantly recognizable.
- **Consistency:** pick one setting and a few recurring props for the episode and describe them with identical words every time, so the episode looks continuous.
- **Variety:** vary framing (wide/close/macro) and arrangement so the cuts are not identical.
- **No people at all:** no humans, no body parts (no hands, fingers, faces, silhouettes of people), no workers, drivers, scientists. Objects rest on surfaces and are never held. Vehicles appear parked and empty.
- **Real historical people (Einstein, Feynman, Turing, Laplace, Bohr …): never draw them, never as an animal either, and never write their names in the scene.** Show their idea with symbolic objects. Pick one symbol per person for the episode and reuse the same words every cut. Suggested symbols:
  - Einstein: a small polished violin resting beside interlocking brass clockwork gears (a fixed, determined world).
  - Feynman: a pair of small bongo drums beside a chalk-dusted dark slate board that is completely blank.
  - Turing / Enigma: an antique wooden cipher machine with three brass rotor wheels and smooth blank round buttons (no letters on it).
  - Laplace's demon: a large antique brass orrery (clockwork model of planets) in a dark study, perfectly ordered.
- **Movies (multiverse, Ant-Man): never show any film character, actor, costume, helmet, suit, logo, poster or recognizable movie scene, and never write a film or character name in the scene.** Show the idea instead: e.g. a quiet cinema with a blank glowing screen, branching corridors of doorways glowing in different colors, a miniature world at the scale of a dewdrop, an antique pocket watch for time travel.
- **Animals:** none, unless the episode's famous image truly needs one (it usually does not; the butterfly in the butterfly-effect episode is fine as a real small butterfly resting on a leaf, at most one).
- **No text anywhere:** no writing, titled books, signs, numbers, formulas, labeled charts, keyboards with letters. Screens may appear only blank and softly glowing, or showing simple wordless shapes (colored rounded blocks, smooth curves, dots).
- **Avoid what the video model breaks** (lessons from earlier episodes):
  - No candles, flames, fire or smoke.
  - No glowing rods, tubes, bars or cylinders, and no pointed light beams (they turn into candles).
  - No cups, mugs, jars, bottles or anything liquid can be poured from; no pouring liquids. The video model lifts upside-down cups and pours from them.
  - No crowds of tiny repeated items (at most 6 of a thing).
  - No mirrors.
  - Do not describe anything as split, cracked, opened in halves or with a gap; the video model tears objects apart.
- **Product cuts** (any cut whose subtitle contains StatUpAI): use exactly this phrase: `a rounded white analysis box glowing softly mint-green, with a small transparent glass sphere holding a tiny golden arrow on its lid, no logo or text on it`. If the line mentions a platform, service, app, research, data or coding, add a small desktop computer with a blank softly glowing screen (or a slim monitor showing wordless colored rounded blocks) beside the box.
- **Grounded quantum visuals:**
  - Qubit: a transparent glass sphere with a small golden arrow inside.
  - Superposition: one object showing two mixed colors, or balanced on its edge.
  - Measurement or observing: a lid lifting, or a small brass magnifier resting nearby.
  - Probability: a small chart of rounded blocks with no labels, or small piles of tokens.
  - Interference: two sets of water ripples overlapping on a shallow tray of water (the tray stays still; nothing is poured).
  - Entanglement: two matching glass spheres joined by a thin glowing thread (a thread, never a rod).
  - Ordinary computer: a small desktop computer with a blank softly glowing screen.
  - Accuracy: mint-green glow; error: soft coral-red glow; the old way: plain grey.

## Motion rules (English)
- At most 260 characters, beginning exactly with: `The camera remains locked off.`
- One or two gentle movements of things already in the image: light pulses softly, a glow brightens, ripples spread, a coin rocks, a gear turns slowly, a thread shimmers, dust drifts.
- Prefer light changes. Avoid actions that make the model invent things: nothing lifts, opens, pours, tears, splits or flies in.
- Include the sentence `Nothing enters the frame.` and end with `then everything holds still.` (or close to it).
- No camera moves, no new objects appearing, no morphing and no hands.

## When done
Return only one short line per episode: the checker's final result (id, cuts, errors, warnings).
