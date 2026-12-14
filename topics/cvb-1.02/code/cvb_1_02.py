import numpy as np
from PIL import Image

# The orchard-gate patch: 3 rows, 3 columns, 3 channels (R, G, B)
patch = np.array([
    [[80, 140, 200], [90, 150, 205], [70, 130, 195]],
    [[40, 160, 50], [200, 40, 30], [45, 155, 55]],
    [[180, 160, 100], [175, 165, 105], [185, 155, 95]],
], dtype=np.uint8)

print(patch.shape)                       # (3, 3, 3)
print(patch[1, 1])                       # [200  40  30] the tomato

red = patch[:, :, 0]
green = patch[:, :, 1]
blue = patch[:, :, 2]
print(red)
print(green)
print(blue)

weights = np.array([0.299, 0.587, 0.114])
grey = np.round(patch.astype(float) @ weights).astype(np.uint8)
print(grey)

average_grey = np.round(patch.astype(float).mean(axis=2)).astype(np.uint8)
print(average_grey)

Image.fromarray(patch, mode="RGB").save("patch_3x3.png")
reloaded = np.array(Image.open("patch_3x3.png"))
print(np.array_equal(reloaded, patch))  # True

for name, channel in [("R", red), ("G", green), ("B", blue)]:
    low = int(((channel >= 0) & (channel < 100)).sum())
    mid = int(((channel >= 100) & (channel < 200)).sum())
    high = int((channel >= 200).sum())
    print(name, low, mid, high)
