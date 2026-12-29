# -*- coding: utf-8 -*-
fn = "post.py"; t = open(fn, encoding="utf-8").read()
reps = [
("concat=n={len(parts)}:v=1:a=0,fps=24:eof_action=pass[cat]",
 "concat=n={len(parts)}:v=1:a=0,fps=24,trim=end_frame={bounds[-1]}[cat]"),
("        n = a1 - a0\n",
 "        n = a1 - a0\n"
 "        # fps=24 after the concat drops the very last frame when the short ends on a still (e.g. a still Elixir card):\n"
 "        # give that last still one spare frame; the trim after fps cuts the total back to exactly bounds[-1].\n"
 "        extra = 1 if a1 == bounds[-1] else 0\n"),
('"-t", f"{(n + 2) / 24:.4f}", "-i", img]', '"-t", f"{(n + 2 + extra) / 24:.4f}", "-i", img]'),
('f"trim=end_frame={n},setpts=PTS-STARTPTS,format=yuv420p[p{len(parts)}]"',
 'f"trim=end_frame={n + extra},setpts=PTS-STARTPTS,format=yuv420p[p{len(parts)}]"'),
]
for a, b in reps:
    assert t.count(a) == 1, a; t = t.replace(a, b)
open(fn, "w", encoding="utf-8").write(t); print("ok")
