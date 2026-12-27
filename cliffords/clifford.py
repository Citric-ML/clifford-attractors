import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

a = 0
b = 0
c = 0
d = 0


def clifford_att(x, y, a=-1.4, b=1.6, c=1.0, d=0.7):
    x_n1 = np.sin(a * y) + c * np.cos(a * x)
    y_n1 = np.sin(b * x) + d * np.cos(b * y)

    return x_n1, y_n1


# params

steps = int(1e5)
increment = 0.01
max_val = 2.0

# initial conditions
x0, y0 = 0.1, -0.1

# Param values
values = np.arange(0, max_val + increment / 2, increment)

# gen figure
fig, ax = plt.subplots(figsize=(8, 8))
fig.patch.set_facecolor("black")
ax.set_facecolor("black")
ax.axis("off")

scatter = ax.scatter([], [], s=0.2, c="white", alpha=0.2)


def update(frame):
    a = b = c = d = values[frame]

    xx = np.empty(steps + 1)
    yy = np.empty(steps + 1)

    xx[0], yy[0] = x0, y0
    for i in range(steps):
        xx[i + 1], yy[i + 1] = clifford_att(xx[i], yy[i], a, b, c, d)

    scatter.set_offsets(np.column_stack((xx, yy)))

    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)

    ax.set_title(f"a={a:.2f}, b={b:.2f}, c={c:.2f}, d={d:.2f}", color="white")

    return scatter


ani = FuncAnimation(fig, update, frames=len(values), interval=100, blit=False)

ani.save("clifford_animation.gif", writer=PillowWriter(fps=10))

plt.close()
