import numpy as np
import matplotlib.pyplot as plt
# Definición de función
def f(x):
    return x**3-5*x+3


# Generación de valores
x = np.linspace(-5, 5, 100) #genera valores
y = f(x)


# Visualización
plt.plot(x, y, 'r-')
plt.grid(True)
plt.title('Función f(x) = x^3 - 5x + 3 = 0')
plt.axhline(y=0, color='k')
plt.axvline(x=0, color='k')
plt.show()

def biseccion_raices():
    """Versión minimalista que encuentra y explica raíces"""
    
    #  FUNCIÓN A EVALUAR (CAMBIA AQUÍ)
    f = lambda x: x**3-5*x+3
    funcion_nombre = "x^3 - 5x +3 = 0"
    
    print(f" ANALIZANDO: {funcion_nombre}")
    print("Las raíces son los valores de x que hacen f(x) = 0")
    print()
    
    # Encontrar raíces en diferentes intervalos
    intervalos = [(-2.5, -2.4)]  # Donde están las raíces
    
    for i, (a, b) in enumerate(intervalos, 1):
        # Método de bisección simple
        if f(a) * f(b) < 0:
            for _ in range(20):
                c = (a + b) / 2
                if f(a) * f(c) < 0:
                    b = c
                else:
                    a = c
            
            raiz = (a + b) / 2
            print(f" RAÍZ {i}: x = {raiz:.6f}")
            
            # Explicar qué representa esta raíz
            if raiz > 0:
                print(f"   → Es la raíz POSITIVA: {raiz:.2f}² = {raiz**2:.2f}")
            else:
                print(f"   → Es la raíz NEGATIVA: ({raiz:.2f})² = {raiz**2:.2f}")
            print()

# Ejecutar
biseccion_raices()
