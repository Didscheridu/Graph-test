import numpy as np
import matplotlib.pyplot as plt

# Gitter für x und y erstellen
x = np.linspace(-1.5, 1.5, 400)
y = np.linspace(-1.5, 1.5, 400)
X, Y = np.meshgrid(x, y)

# Implizite Gleichung der Herz-Kurve
F = (X**2 + Y**2 - 1)**3 - X**2 * Y**3

# Plotten
plt.figure(figsize=(6, 6))
plt.contour(X, Y, F, levels=[0], colors='red', linewidths=2)
plt.title("Herz-Kurve")
plt.xlabel("x")
plt.ylabel("y")
plt.grid(True)
plt.axis('equal')
plt.show()
