import colorsys

import numpy as np
from PIL import Image

# The three provided arrays, exactly as shipped in the repo
# (capstone-1/data/). In the repo the learner loads them from
# CSV files; here they are written out so the listing is one
# runnable whole.
well = np.array([
    [200, 200, 200, 200, 200, 200],
    [40, 40, 40, 120, 120, 120],
    [40, 40, 40, 120, 120, 120],
    [40, 40, 90, 120, 120, 120],
    [40, 40, 40, 120, 120, 120],
    [40, 40, 40, 120, 120, 120],
], dtype=np.uint8)

flags = np.array([
    [(215, 0, 0), (215, 0, 0), (0, 100, 50), (0, 100, 50)],
    [(215, 0, 0), (215, 0, 0), (0, 100, 50), (0, 100, 50)],
    [(30, 200, 90), (30, 200, 90), (240, 220, 40), (240, 220, 40)],
    [(30, 200, 90), (30, 200, 90), (240, 220, 40), (240, 220, 40)],
], dtype=np.uint8)

lamp_pixels = [(255, 10, 0), (255, 0, 20)]

print("well shape, dtype:", well.shape, well.dtype)
print("well sum, mean:", int(well.sum()), round(float(well.mean()), 2))

Image.fromarray(well, mode="L").save("well.png")
reloaded = np.array(Image.open("well.png"))
print("well round trip identical:", bool(np.array_equal(reloaded, well)))

weights = np.array([0.299, 0.587, 0.114])
grey_flags = np.round(flags.astype(float) @ weights).astype(np.uint8)
print("flags as weighted greyscale:")
print(grey_flags)
print("red channel, top row:", flags[0, :, 0].tolist())


def hue_degrees(rgb):
    r, g, b = (int(c) / 255 for c in rgb)
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    return round(h * 360, 1), round(s, 3), round(v, 3)


print("crimson square hue, sat, value:", hue_degrees((215, 0, 0)))
print("teal-green square hue, sat, value:", hue_degrees((0, 100, 50)))
print("lamp hues:", [hue_degrees(p)[0] for p in lamp_pixels])


def apply_kernel(image, kernel):
    image = image.astype(float)
    out = np.zeros((image.shape[0] - 2, image.shape[1] - 2))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = (image[i:i + 3, j:j + 3] * kernel).sum()
    return out


blur = np.ones((3, 3)) / 9
sobel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
print("well blurred (valid region, 1 dp):")
print(np.round(apply_kernel(well, blur), 1))
edges = apply_kernel(well, sobel_x)
print("well Sobel-x (valid region):")
print(edges.astype(int))
print("edge cells above 100:", int((np.abs(edges) > 100).sum()))
print("edge cells at or above 300:", int((np.abs(edges) >= 300).sum()))
