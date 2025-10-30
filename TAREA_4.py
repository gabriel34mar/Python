import matplotlib.pyplot as plt
import itertools as tls

# Definir la moneda
moneda = ["C", "S"]

# Crear el espacio muestral (todas las combinaciones de 3 monedas)
espacio_moneda = list(tls.product(moneda, repeat=3))
print("Espacio muestral:", espacio_moneda)

# Contar cuántos eventos tienen al menos una 'C'
eventos_con_c = [evento for evento in espacio_moneda if "C" in evento]
num_eventos_con_c = len(eventos_con_c)
num_eventos_sin_c = len(espacio_moneda) - num_eventos_con_c

# Datos para graficar
categorias = ['Al menos una C', 'Sin C']
valores = [num_eventos_con_c, num_eventos_sin_c]

# Graficar
plt.bar(categorias, valores, color=['blue', 'red'])
plt.title("Frecuencia de eventos con al menos una C")
plt.ylabel("Número de eventos")
plt.show()
