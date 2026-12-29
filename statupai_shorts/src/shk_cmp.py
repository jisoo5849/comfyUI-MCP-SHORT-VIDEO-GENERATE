import shake
for name, p in (("LTX", "vids/s01_story_orig.mp4"), ("Wan", "vids/s01_wan_story.mp4")):
    print(name, [(s["scene"], s["shake"], s["jumps"], s["move"]) for s in shake.measure(p)])
