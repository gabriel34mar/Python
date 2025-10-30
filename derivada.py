import sympy as sp
x=sp.Symbol("x")
f=x**2+3*x+2

f_derivada=sp.diff(f,x)
print("f'(x)= ",f_derivada)

valor=f_derivada.subs(x,2)
print("f'(2)=", valor)

#funcion trigonometrica
f_trigonometica=sp.sin(x)
f_derivada=sp.diff(f_trigonometica,x)
print("f' (x)=,",f_derivada)
