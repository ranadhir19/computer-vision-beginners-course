import numpy as np
from PIL import Image

lamp = np.array([
    [20, 20, 20, 20, 20],
    [20, 180, 180, 180, 20],
    [20, 180, 240, 180, 20],
    [20, 180, 180, 180, 20],
    [20, 20, 20, 20, 20],
], dtype=np.uint8)

print(lamp.shape)                        # (5, 5)
print(lamp.dtype)                        # uint8
print(lamp.min(), lamp.max())            # 20 240
print(lamp.mean())                       # 80.0

Image.fromarray(lamp, mode="L").save("lamp_5x5.png")
reloaded = np.array(Image.open("lamp_5x5.png"))
print(np.array_equal(reloaded, lamp))    # True

centre = lamp[1:4, 1:4]
print(centre)                            # 180s around the 240

naive = lamp + 30
print(naive[2, 2])                       # 14 — the uint8 wrap

brighter = np.clip(lamp.astype(int) + 30, 0, 255).astype(np.uint8)
print(brighter)                          # the whiteboard table
