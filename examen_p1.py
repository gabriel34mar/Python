import numpy as np 
import sympy as sp
import matplotlib.pyplot as plt
media_cantidad = int(7)
laton_cantidad = int(10)
misil_cantidad = int(2)
caguama_cantidad = int(5)


media   = np.array([media_cantidad,  media_cantidad*19,  media_cantidad*355])
laton   = np.array([laton_cantidad,  laton_cantidad*23,  laton_cantidad*435])
misil   = np.array([misil_cantidad,  misil_cantidad*32,  misil_cantidad*710])
caguama = np.array([caguama_cantidad, caguama_cantidad*41, caguama_cantidad*940])

resultado = media + laton + misil + caguama

print("La primera columna es la cantidad de cervezas vendidas, la segunda es la cantidad en pesos y la tercera en ml")
print(resultado)

#Segundo ejercicio


x = sp.Symbol("x")
f = 50*x - 0.5*x**2
f_derivada=50-1*x
f_derivada = sp.diff(f, x)
print("f'(x)= ", f_derivada)

f_num = sp.lambdify(x, f, "numpy")
f_der= sp.lambdify(x,f_derivada,"numpy")

X = np.linspace(-5, 100, 200)  
Y = f_num(X)
Y_der= f_der(X)

plt.plot(X, Y, 'r-', label="f(x) = 50x - 0.5x²")
plt.plot(X,Y_der, "b-")
plt.grid(True)
plt.title('Funcion f(x) = 50x - 0.5x**2')
plt.axhline(y=0, color='k')
plt.axvline(x=0, color='k')
plt.legend()
plt.show()
print("Despues de 50 anuncios ya no conviene ")


