import sys, numpy as np, shake
d, prev = [], None
for fr in shake.frames(sys.argv[1]):
    F = shake.spec(fr)
    d.append((0.0, 0.0) if prev is None else shake.shift(prev, F))
    prev = F
d = np.array(d)
print("frames", len(d), "bounds", list(shake.BOUNDS))
for i, (dx, dy) in enumerate(d):
    if abs(dx) >= 0.4 or abs(dy) >= 0.4:
        print(f"  frame {i}: dx {dx:+.2f} dy {dy:+.2f}")
