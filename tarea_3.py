import numpy as np
import matplotlib.pyplot as plt

# Vector original
v = np.array([1, 2])

# Matrices de transformacion
S = np.array([[2, 0], [0, 0.5]])   # Escalado
R = np.array([[0, -1], [1, 0]])    # Rotacion 90° CCW
F = np.array([[-1, 0], [0, 1]])    # Reflexion eje Y

# Aplicar transformaciones
v_esc = S @ v
v_rot = R @ v_esc
v_final = F @ v_rot

print("Vector original:", v)
print("Despues de escalado:", v_esc)
print("Despues de rotacion:", v_rot)
print("Despues de reflexion:", v_final)

# Graficar
plt.figure()
plt.quiver(0,0,v[0],v[1],angles="xy",scale_units="xy",scale=1,color="r",label="Original")
plt.quiver(0,0,v_esc[0],v_esc[1],angles="xy",scale_units="xy",scale=1,color="b",label="Escalado")
plt.quiver(0,0,v_rot[0],v_rot[1],angles="xy",scale_units="xy",scale=1,color="g",label="Rotado")
plt.quiver(0,0,v_final[0],v_final[1],angles="xy",scale_units="xy",scale=1,color="m",label="Final")

plt.axhline(0,color="black")
plt.axvline(0,color="black")
plt.xlim(-3,3)
plt.ylim(-3,3)
plt.grid()
plt.legend()
plt.title("Transformaciones de un vector en 2D")
plt.show()
