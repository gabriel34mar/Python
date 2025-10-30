import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Defino dos vectores en 3D
v1 = np.array([2, 1, 3])
v2 = np.array([1, 4, 2])

# Suma
suma = v1 + v2

# Producto escalar
producto_escalar = np.dot(v1, v2)

# Producto vectorial
producto_vectorial = np.cross(v1, v2)

# Normas
norma_v1 = np.linalg.norm(v1)
norma_v2 = np.linalg.norm(v2)

# Ángulo entre v1 y v2: cosθ = (v1·v2) / (||v1||*||v2||)
angulo_rad = np.arccos(producto_escalar / (norma_v1 * norma_v2))
angulo_deg = np.degrees(angulo_rad)

# Resultados en pantalla
print("\n=== Vectores 3D ===")
print("v1:", v1)
print("v2:", v2)
print("Suma v1+v2:", suma)
print("Producto escalar v1·v2:", producto_escalar)
print("Producto vectorial v1xv2:", producto_vectorial)
print("Norma de v1:", norma_v1)
print("Norma de v2:", norma_v2)
print("Ángulo entre v1 y v2 (rad):", angulo_rad)
print("Ángulo entre v1 y v2 (deg):", angulo_deg)

# Graficar en 3D
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

# Dibujar vectores
ax.quiver(0, 0, 0, v1[0], v1[1], v1[2], color="r", label="v1")
ax.quiver(0, 0, 0, v2[0], v2[1], v2[2], color="b", label="v2")
ax.quiver(0, 0, 0, suma[0], suma[1], suma[2], color="g", label="v1+v2")
ax.quiver(0, 0, 0, producto_vectorial[0], producto_vectorial[1], producto_vectorial[2], color="m", label="v1xv2")

# Configuración de la gráfica
ax.set_xlim([0, max(v1[0], v2[0], suma[0])+2])
ax.set_ylim([0, max(v1[1], v2[1], suma[1])+2])
ax.set_zlim([0, max(v1[2], v2[2], suma[2])+2])
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.legend()
ax.set_title("Vectores en 3D")
plt.show()
