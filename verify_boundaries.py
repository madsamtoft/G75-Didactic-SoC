import sys
import numpy as np


def read_pgm(filename):
    tokens = []

    with open(filename) as f:
        for line in f:
            tokens.extend(line.split("#")[0].split())

    assert tokens[0] == "P2"

    width, height = map(int, tokens[1:3])
    return np.array(tokens[4:], dtype=int).reshape(height, width)


def sobel_reference(img):
    height, width = img.shape
    result = np.zeros_like(img)

    # Replicate pixels outside the image boundaries
    padded = np.pad(img, 1, mode="edge")

    for y in range(height):
        for x in range(width):
            p = padded[y:y+3, x:x+3]

            dx = (
                p[0, 2] - p[0, 0]
                + 2 * (p[1, 2] - p[1, 0])
                + p[2, 2] - p[2, 0]
            )

            dy = (
                p[0, 0] - p[2, 0]
                + 2 * (p[0, 1] - p[2, 1])
                + p[0, 2] - p[2, 2]
            )

            s = abs(dx) + abs(dy)

            # Exact RTL division approximation
            result[y, x] = (
                s + (s >> 2) + (s >> 4)
                + (s >> 6) + (s >> 8)
                + (s >> 10) + 7
            ) >> 3

    return result


source = read_pgm(sys.argv[1])
rtl = read_pgm(sys.argv[2])
reference = sobel_reference(source)

assert rtl.shape == reference.shape

error = rtl != reference

regions = {
    "Top edge": error[0, 1:-1],
    "Bottom edge": error[-1, 1:-1],
    "Left edge": error[1:-1, 0],
    "Right edge": error[1:-1, -1],
    "Top-left corner": error[0, 0],
    "Top-right corner": error[0, -1],
    "Bottom-left corner": error[-1, 0],
    "Bottom-right corner": error[-1, -1],
    "Interior": error[1:-1, 1:-1],
}

for name, region in regions.items():
    count = np.count_nonzero(region)
    print(f"{name:25s}: {count} mismatches")

print(f"\nTotal mismatches: {np.count_nonzero(error)}")
print(f"Maximum absolute error: {np.max(abs(rtl-reference))}")

assert not np.any(error), "Verification failed"
print("PASS")