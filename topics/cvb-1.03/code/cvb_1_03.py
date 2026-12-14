import numpy as np
from scipy.signal import convolve2d

# The beacon grid: 5 rows, 5 columns, greyscale (decimals, so
# fractional weights and outputs are not rounded by storage)
grid = np.array([
    [10, 10, 10, 10, 10],
    [10, 50, 50, 50, 10],
    [10, 50, 90, 50, 10],
    [10, 50, 50, 50, 10],
    [10, 10, 10, 10, 10],
], dtype=float)

print(grid.shape)                 # (5, 5)
print(grid.sum(), grid.mean())    # 650.0 26.0

def apply_kernel(image, kernel):
    kh, kw = kernel.shape
    oh = image.shape[0] - kh + 1
    ow = image.shape[1] - kw + 1
    out = np.zeros((oh, ow))
    for i in range(oh):
        for j in range(ow):
            patch = image[i:i + kh, j:j + kw]
            out[i, j] = (patch * kernel).sum()
    return out

blur = np.ones((3, 3)) / 9.0
print(blur.sum())                 # 1.0
blurred = apply_kernel(grid, blur)
print(np.round(blurred, 1))       # the whiteboard table

# Library check: blur is symmetric, so the library's
# (flipping) convolution and our (non-flipping) slide agree.
lib = convolve2d(grid, blur, mode="valid")
print(np.allclose(blurred, lib))  # True

sharpen = np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]],
                   dtype=float)
print(sharpen.sum())              # 1.0
sharp = apply_kernel(grid, sharpen)
print(sharp)                      # centre 250, corners 130
print(np.clip(sharp, 0, 255))     # display scale, unchanged

# Zero padding keeps the output 5 by 5; corners fall to 9.
padded = np.pad(grid, 1, mode="constant")
blurred_full = apply_kernel(padded, blur)
print(np.round(blurred_full).astype(int))
