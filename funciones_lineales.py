import numpy as np
import matplotlib.pyplot as plt
import math
# Definición de función
def f_positiva(x):
    return x+5

def f_negativa(x):
    return -x-3 #identacion , sangria(obligatorio)

def f_sinc(x):
    return x*0+2
# Generación de valores
x = np.linspace(-5, 5, 100) #genera valores
y_pos = f_positiva(x)
y_neg = f_negativa(x)
y_sinc= f_sinc(x)

# Visualización
plt.plot(x, y_pos, 'r-')
plt.plot(x,y_neg,"b")
plt.plot(x,y_sinc,"g")
plt.grid(True)
plt.title('Función f(x) =pos,sin,neg')
plt.axhline(y=0, color='k')
plt.axvline(x=0, color='k')
plt.show()