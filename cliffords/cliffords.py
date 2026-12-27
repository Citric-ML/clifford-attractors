import numpy as np
import matplotlib.pyplot as plt
import random

a = 1.4
b = 1.6
c = 1.0
d = 0.7
is_worthy = False


def clifford_att(x, y, a=-1.4, b=1.6, c=1.0, d=0.7):
    x_n1 = np.sin(a * y) + c * np.cos(a * x)
    y_n1 = np.sin(b * x) + d * np.cos(b * y)

    return x_n1, y_n1


steps = int(1e6)

# init solutions array (+1 for initial conditions accounted)

xx = np.empty(steps + 1)
yy = np.empty(steps + 1)

xx[0], yy[0] = (0.1, -0.1)
for j in range(5):
    while is_worthy == False:
        a, b, c, d = (random.uniform(0.1, 2) for _ in range(4))
        for i in range(steps):
            # calc successive states
            x_dot, y_dot = clifford_att(xx[i], yy[i], a=a, b=b, c=c, d=d)
            xx[i + 1] = x_dot
            yy[i + 1] = y_dot
        # calc spacial occupancy to filter out unstructured forms
        hist, xedges, yedges = np.histogram2d(xx, yy, bins=100)

        occupancy = np.count_nonzero(hist) / hist.size
        print(f"a: {a} || b: {b} || c: {c} || d: {d}")

        if occupancy > 0.5:
            is_worthy = True
            print("------------------Found!")
        else:
            print("below occupancy")
    plt.figure(figsize=(5, 5))
    plt.plot(xx, yy, ".", color="white", alpha=0.2, markersize=0.2)
    plt.axis("off")

    plt.savefig(
        f"cliff{j}.png", dpi=300, pad_inches=0, bbox_inches="tight", facecolor="black"
    )
    plt.close()
    is_worthy = False
