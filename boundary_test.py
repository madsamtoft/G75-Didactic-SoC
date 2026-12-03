import numpy as np

rng = np.random.default_rng()
img = rng.integers(0, 256, size=(288, 352))

for i in range(10):
    with open("board_img/in/random/random" + str(i) + ".pgm", "w") as f:
        f.write("P2\n352 288\n255\n")
        np.savetxt(f, img, fmt="%d")