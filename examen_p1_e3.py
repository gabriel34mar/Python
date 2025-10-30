import numpy as np
import matplotlib.pyplot as plt
import sympy as sp

def r(x):
    return 30 - 0.2*x
x = sp.Symbol('x')
f = 30-.2*x
integral = sp.integrate(f,x)
print("Integral : ",integral)
def R(x):
    return 30*x - 0.1*x**2

x_vals = np.linspace(0, 50, 100)
r_vals = r(x_vals)
R_vals = R(x_vals)


plt.figure(figsize=(10,5))
plt.plot(x_vals, R_vals, label="Ingreso acumulado R(x)", color="blue", linewidth=2)
plt.fill_between(x_vals,R_vals,alpha=0.3,color="skyblue",label="Area bajo la curva")
plt.scatter(50, R(50), color="red")
plt.title("Ingreso acumulado por venta de caguamas")
plt.xlabel("Cantidad de caguamas (x)")
plt.ylabel("Ingresos acumulados R(x)")
plt.legend()
plt.grid(True)
plt.show()
