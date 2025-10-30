import matplotlib.pyplot as plt
import sympy as sp
import numpy as np
X = np.linspace(-100,100,100)
x = sp.Symbol('x')
f_1 = 4*x**3 -2*x+5
f_2= 2*x+1
f_3=sp.sin(x)
f_4=sp.E**-x
f_5=np.cos(X)
integral_1 = sp.integrate(f_1,x)
print("Integral uno",integral_1)
integral_2=sp.integrate(f_2,(x,1,3))
print("Integral def 2 es:",integral_2)
integral_3=sp.integrate(f_3,(x,0,sp.pi))
print("integral 3 es:", integral_3)
integral_4=sp.integrate(f_4,(x,0,sp.oo))
print("Integral 4 es:",integral_4)
plt.plot(X,f_5,label="f(X)=cos(x)")
plt.fill_between(X,f_5,alpha=0.3,color="skyblue",label="Area bajo la curva")
plt.axhline(0,color="black",linewidth=.5)
plt.axvline(0,color="black",linewidth=.5)
plt.legend()
plt.title("integral definida area bajo la curva ")
plt.show()
