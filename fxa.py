import sympy as sp
#integral indefinida
x = sp.Symbol('x')
f = x**2 +3*x+2
integral = sp.integrate(f,x)
print("Integral de f(x)=",integral)
#integral definida
area= sp.integrate(f,(x,0,2))
print("area bajo la curva entre 0 y 2",area)

#Funcion trigonometrica
f_trigonometrica= sp.sin(x)
integral_trigonometrica=sp.integrate(f_trigonometrica,x)
print("La funcion trigonometrica integrda es:",integral_trigonometrica)

#Intergal al infinito 
f_impropia=1/x**2
print("La funcion impropia es",sp.integrate(f_impropia,x))
area_impropia=sp.integrate(f_impropia,(x,1,sp.oo))
print("La funcion a infinito integrada es:",area_impropia)


