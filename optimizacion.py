import numpy as np

# Funcion univariada
def f(x):
    return x**2

def derivada(x):
    return 2*x

# Funcion multivariada
def f_multivariante(x, y):
    return x**2 + y**2 - 4*x - 6*y

def f_derivada_multi(x, y):
    return np.array([2*x - 4, 2*y - 6])

# Parte univariada
x = 10.0
lr = 0.1
for i in range(10):
    x = x - lr * derivada(x)
    print(f"Iteracion {i+1:02d}: x = {x:.4f}, f(x) = {f(x):.4f}")

print()

# Parte multivariada
x, y = 2.0, 3.0
lr = 0.1
for i in range(10):
    grad = f_derivada_multi(x, y)
    x, y = np.array([x, y]) - lr * grad
    print(f"Iteracion {i+1:02d}: (x,y) = ({x:.4f},{y:.4f}), f(x,y) = {f_multivariante(x,y):.6f}")
