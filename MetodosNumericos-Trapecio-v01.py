import numpy as np

def trapecio(f, a, b, n):
    """
    Calcula el área bajo la curva f(x) en el intervalo [a, b]
    usando el método del trapecio con n subintervalos.

    Parámetros:
    f : función
        La función f(x) a integrar.
    a : float
        Límite inferior del intervalo.
    b : float
        Límite superior del intervalo.
    n : int
        Número de subintervalos (cuantos más, más preciso).

    Retorna:
    float
        Aproximación del área bajo la curva.
    """
    # Paso (ancho de cada subintervalo)
    h = (b - a) / n
    
    # Suma de las áreas de los trapecios
    area = 0.5 * (f(a) + f(b))  # extremos
    for i in range(1, n):
        area += f(a + i * h)
    
    return area * h

# Ejemplo de uso:
# f(x) = x^2 en [0, 1]
f = lambda x: x**2

a = 0
b = 1
n = 1000  # más subintervalos, más precisión

resultado = trapecio(f, a, b, n)
print(f"Área aproximada bajo la curva de x^2 entre {a} y {b}: {resultado}")
