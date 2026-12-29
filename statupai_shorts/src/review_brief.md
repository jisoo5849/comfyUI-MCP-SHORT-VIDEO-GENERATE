# Review brief: pick the best scene image (text must be spelled exactly)

You are reviewing AI-generated blueprint infographic images for short promo videos. For every scene key in your range, there is one review sheet PNG showing 2–3 candidate images side by side, each tagged in its top-left corner as `j0`, `j1`, `j2` (`j3`… possible) with `OK` or `REJECT` (REJECT = an automatic pixel check found a white outer frame or a drawing running into the bottom caption area; never pick a REJECT candidate).

Files (absolute paths):
- Sheets: `C:\Users\shj04\AppData\Local\Temp\claude\s\928896886257\scratchpad\sf67\sheets\<key>.png`
- Manifest with expected text and layout per key: given in your task message (a JSON file path). `expected_text` lists every word/label that should appear on the image; `layout` describes the intended drawing.

For each key, open the sheet with the Read tool and judge each OK candidate:
1. **Spelling is the top priority.** Every expected label must be present and spelled exactly (case-insensitive). A misspelled, duplicated-wrong, garbled, or half-missing word disqualifies the candidate. Extra stray text (gibberish letters, made-up words, numbers not in the expected list) also disqualifies it. Small label `H` gates and `q0..q3` wire labels: minor imperfections are OK, but they must read as H / q0–q3.
2. The drawing should roughly match the layout description (e.g. right number of boxes, a table where a table is expected). Small deviations are fine.
3. The bottom quarter should be empty (captions go there).
4. No white page border / frame around the image.
Prefer the cleanest, most legible candidate. If two are equally good, prefer the one whose layout best matches.

If you are unsure whether a word is spelled right because it is small, zoom by reading the sheet again carefully; do not guess — mark it as a failure if a letter looks wrong.

Return ONLY a JSON object (no prose) mapping each key to a result:
```json
{"s01_k1": {"pick": "j1", "note": ""}, "s01_k2": {"pick": null, "note": "j0 'HYBRD', j1 frame, j2 extra text"}}
```
`pick` is the chosen candidate tag, or `null` if no candidate passes. Keep notes short (what was wrong). Review every key in your range; do not skip any.
