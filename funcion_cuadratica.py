import numpy as np
import matplotlib.pyplot as plt
# Definición de función
def f(x):
    return x**2 + 2*x - 3

def funcion_lineal(x):
    return 2*x+1 #identacion , sangria(obligatorio)

def funcion_trigonometrica(x):
    return np.sin(x)
# Generación de valores
x = np.linspace(-5, 5, 100) #genera valores
y = f(x)
y_lineal = funcion_lineal(x)
y_trigo=funcion_trigonometrica(x)

# Visualización
plt.plot(x, y, 'r-')
plt.plot(x,y_lineal,"b")
plt.plot(x,y_trigo,"g")
plt.grid(True)
plt.title('Función f(x) = x² + 2x - 3')
plt.axhline(y=0, color='k')
plt.axvline(x=0, color='k')
plt.show()