from PIL import Image
import lib
ims = [Image.open(f"chosen/sf67_s01_k{k}.png").convert("RGB") for k in range(1, 6)] + [Image.open("chosen/sf67_end1.png").convert("RGB")]
print([im.size for im in ims])
W, H = 300, 533
sh = Image.new("RGB", (6 * (W + 6), H), (255, 0, 255))
for i, im in enumerate(ims): sh.paste(im.resize((W, H)), (i * (W + 6), 0))
sh.save("sheet01.png")
s = [x for x in lib.all_specs() if x[0] == 1][0]
for c in s[4]: print(c)
print("validate:", lib.validate([s]))
