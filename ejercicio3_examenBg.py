import numpy as np
import matplotlib.pyplot as plt


tiempos = np.array([0, 10, 20, 35, 45, 50, 60])     # segundos
velocidades = np.array([2.0, 4.5, 6.2, 7.8, 7.0, 6.0, 4.0])  # m/s


def trapecio_datos(x, y):
    area = 0
    for i in range(len(x)-1):
        h = x[i+1] - x[i]
        area += h * (y[i] + y[i+1]) / 2
    return area


distancia = trapecio_datos(tiempos, velocidades)
print(f"Distancia recorrida aproximada: {distancia:.2f} m")


plt.plot(tiempos, velocidades, 'bo-', label="Velocidad (m/s)")
plt.fill_between(tiempos, velocidades, alpha=0.2, color="skyblue")
plt.title("Velocidad vs Tiempo")
plt.xlabel("Tiempo (s)")
plt.ylabel("Velocidad (m/s)")
plt.grid(True, alpha=0.3)
plt.legend()
plt.show()



