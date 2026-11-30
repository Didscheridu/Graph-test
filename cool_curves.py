import numpy as np
import matplotlib.pyplot as plt

# 1. Schmetterlingskurve (Butterfly Curve)
t = np.linspace(0, 12 * np.pi, 1000)
x_butterfly = np.sin(t) * (np.exp(np.cos(t)) - 2 * np.cos(4 * t) - np.sin(t / 12)**5)
y_butterfly = np.cos(t) * (np.exp(np.cos(t)) - 2 * np.cos(4 * t) - np.sin(t / 12)**5)

# 2. Astroide (Astroid)
t_astroid = np.linspace(0, 2 * np.pi, 1000)
x_astroid = np.cos(t_astroid)**3
y_astroid = np.sin(t_astroid)**3

# Plotten
fig, axs = plt.subplots(1, 2, figsize=(12, 6))

axs[0].plot(x_butterfly, y_butterfly, color='purple')
axs[0].set_title('Schmetterlingskurve')
axs[0].axis('equal')

axs[1].plot(x_astroid, y_astroid, color='teal')
axs[1].set_title('Astroide')
axs[1].axis('equal')

plt.tight_layout()
plt.show()
