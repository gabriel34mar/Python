import numpy as np 
from scipy.linalg import lu

A=np.array([[2,3],[4,7]])
B=np.array([8,18])
#L= a matriz triangular inferior 

P,L,U =lu(A)

print("Matriz P: ",P)
print("Matriz de L: ",L)
print("Matiz de U: ",U)

#resolver usando Lu
#Paso 1 L*y = P*b
y=np.linalg.solve(L,P@B)
#Paso 2: U * x=y
x = np.linalg.solve(U,y)

print("Solucion (x,y) ",x)
