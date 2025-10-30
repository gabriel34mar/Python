import matplotlib.pyplot as plt
import numpy as np
def funcion_tan(x):
    return np.tan(x) #identacion , sangria(obligatorio)
def funcion_cos(x):
    return np.cos(x)
def funcion_sin(x):
    return np.sin(x)
# Generación de valores
x = np.linspace(-5, 5, 100) #genera valores
y_sin = funcion_sin(x)
y_cos=funcion_cos(x)
y_tan=funcion_tan(x)


# Visualización
plt.plot(x, y_sin, 'r-')
plt.plot(x,y_cos,"b")
plt.plot(x,y_tan,"g")
plt.grid(True)
plt.title('Función cos,sin,tan de (x)')
plt.axhline(y=0, color='k')
plt.axvline(x=0, color='k')
plt.show()