import numpy as np
import matplotlib.pyplot as plt

# Defino dos vectores en 2D
v1 = np.array([3, 4])
v2 = np.array([1, 2])

# Suma
suma = v1 + v2

# Producto escalar
producto_escalar = np.dot(v1, v2)

# Normas
norma_v1 = np.linalg.norm(v1)
norma_v2 = np.linalg.norm(v2)

# Resultados en pantalla
print("=== Vectores 2D ===")
print("v1:", v1)
print("v2:", v2)
print("Suma v1+v2:", suma)
print("Producto escalar v1·v2:", producto_escalar)
print("Norma de v1:", norma_v1)
print("Norma de v2:", norma_v2)

# Graficar
plt.figure()
plt.quiver(0, 0, v1[0], v1[1], angles="xy", scale_units="xy", scale=1, color="r", label="v1")
plt.quiver(0, 0, v2[0], v2[1], angles="xy", scale_units="xy", scale=1, color="b", label="v2")
plt.quiver(0, 0, suma[0], suma[1], angles="xy", scale_units="xy", scale=1, color="g", label="v1+v2")

plt.xlim(0, max(v1[0], v2[0], suma[0])+2)
plt.ylim(0, max(v1[1], v2[1], suma[1])+2)
plt.axhline(0, color="black")
plt.axvline(0, color="black")
plt.legend()
plt.title("Vectores en 2D")
plt.grid()
plt.show()
