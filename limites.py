# lim x->2 x^2+3x
# 2^2 + 3*2 = 10

import sympy as sp

# Límite de una función cuadrática
x = sp.Symbol('x')

f1 = x**2 + 3*x
limite = sp.limit(f1, x, 2)
print("lim x->2 (x^2 + 3x) = ", limite)

# Límite de una función trigonométrica (sin)
f2 = sp.sin(x)/x
limite = sp.limit(f2, x, 0)
print("lim x->0 sin(x)/x = ", limite)

# Límite al infinio
f3 = 1/x
limite = sp.limit(f3, x, sp.oo)
print("lim x->oo 1/x = ", limite)

# lim x->Pi/2 tan(x)
f4 = sp.tan(x)
limite_izquierdo = sp.limit(f4, x, sp.pi/2, dir="-")
limite_derecho = sp.limit(f4, x, sp.pi/2, dir="+")
print("Limite izquierdo = ", limite_izquierdo)
print("Limite derecho = ", limite_derecho)