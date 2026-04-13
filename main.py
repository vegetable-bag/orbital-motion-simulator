import numpy as np
import matplotlib.pyplot as plt

G = 6.67430e-11  # gravitational constant

# Masses
M = 1.989e30  # mass of sun
m = 5.972e24  # mass of earth

# Initial conditions
r = np.array([1.5e11, 0])  # position (meters)
v = np.array([0, 30000])   # velocity (m/s)

dt = 1000  # time step
positions = []

for _ in range(10000):
    distance = np.linalg.norm(r)
    force = -G * M * m * r / distance**3
    acceleration = force / m

    v += acceleration * dt
    r += v * dt

    positions.append(r.copy())

positions = np.array(positions)

plt.plot(positions[:, 0], positions[:, 1])
plt.title("Orbital Motion Simulation")
plt.xlabel("X Position (m)")
plt.ylabel("Y Position (m)")
plt.axis("equal")
plt.show()
