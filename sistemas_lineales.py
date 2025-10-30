import numpy as np

# Pedir el tamaño del sistema
n = int(input("Introduce el numero de ecuaciones/variables: "))

# Crear matriz de coeficientes y vector independiente
A = []
b = []

print("Introduce los coeficientes de la matriz A (fila por fila):")
for i in range(n):
    fila = list(map(float, input(f"Fila {i+1}: ").split()))
    A.append(fila)

print("Introduce los terminos independientes (vector b):")
for i in range(n):
    val = float(input(f"b[{i+1}]: "))
    b.append(val)

# Convertir a arrays de numpy
A = np.array(A)
b = np.array(b)

# Resolver el sistema
try:
    x = np.linalg.solve(A, b)
    print("\nLa solucion es:")
    for i in range(n):
        print(f"x{i+1} = {x[i]:.6f}")
except np.linalg.LinAlgError:
    print("\nEl sistema no tiene solucion unica (puede ser infinito o no tener).")
