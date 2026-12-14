import numpy as np

# The slide from CVB 1.03, carried over unchanged.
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

step = np.array([[30, 30, 30, 110, 110]] * 5, dtype=float)
print(step.shape)                 # (5, 5)
print(step.sum(), step.mean())    # 1550.0 62.0
print(np.diff(step[0]))           # [ 0.  0. 80.  0.]

sobel_x = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]],
                   dtype=float)
# sobel_y is sobel_x with rows and columns exchanged.
sobel_y = np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]],
                   dtype=float)
print(sobel_x.sum(), sobel_y.sum())  # 0.0 0.0

gx = apply_kernel(step, sobel_x)
gy = apply_kernel(step, sobel_y)
print(gx)                         # 0, 320, 320 in every row
print(gy)                         # all zero
magnitude = np.sqrt(gx ** 2 + gy ** 2)
print(magnitude)                  # same as gx here

print(magnitude > 100)            # strong step passes
weak = np.array([[30, 30, 30, 50, 50]] * 5, dtype=float)
weak_gx = apply_kernel(weak, sobel_x)
print(weak_gx)                    # 0, 80, 80 in every row
print(weak_gx > 100)              # weak step fails at 100
print(magnitude > 400)            # nothing passes at 400

corner = np.array([
    [10, 10, 10, 10, 10],
    [10, 10, 10, 10, 10],
    [10, 10, 90, 90, 90],
    [10, 10, 90, 90, 90],
    [10, 10, 90, 90, 90],
], dtype=float)
print(corner.sum(), corner.mean())  # 970.0 38.8
cgx = apply_kernel(corner, sobel_x)
cgy = apply_kernel(corner, sobel_y)
print(cgx)
print(cgy)
print(np.round(np.sqrt(cgx ** 2 + cgy ** 2), 1))
centre = corner[1:4, 1:4]
print(apply_kernel(centre, sobel_x),
      apply_kernel(centre, sobel_y))  # 240, 240
