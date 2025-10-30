import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

tiempos = [2, 3, 5, 7, 3, 4, 6, 8, 2, 3, 
           5, 7, 6, 4, 5, 3, 2, 6, 8, 9, 
           4, 5, 7, 6, 3, 2, 4, 6, 7, 5]

# Estadísticas
media = np.mean(tiempos)
mediana = np.median(tiempos)
valores, cuentas = np.unique(tiempos, return_counts=True)
tiempos_series = pd.Series(tiempos)
moda = tiempos_series.mode().tolist()
varianza = np.var(tiempos, ddof=1)
rango = np.ptp(tiempos)
desv_std = np.std(tiempos, ddof=1)
coef_var = desv_std / media

print(f"Media: {media:.2f}, Mediana: {mediana}, Moda: {moda}")
print(f"Varianza: {varianza:.2f}, Rango: {rango}, Desv.Std: {desv_std:.2f}, CV: {coef_var:.2%}")

# Graficas
plt.bar(valores, cuentas, color="skyblue", edgecolor="black")
plt.title("Diagrama de Barras")
plt.show()

plt.hist(tiempos, bins=range(min(tiempos), max(tiempos)+2), color="lightgreen", edgecolor="black", align="left")
plt.title("Histograma")
plt.show()
