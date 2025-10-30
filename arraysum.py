# m= # de filas 
# n= # de columnas 
# M*N
import numpy as np

A= np.array([[1,2],[3,4]])
B= np.array([[5,6],[7,8]])
C= np.array([[1,2],[3,4],[5,6]])
print("La suma de A + B es = ", A + B)
print("La resta de A-B es =",A-B)
print(" Multiplicar por un escalar: ",A*7)
print("Producto matricial: ", np.dot (A,B) )
print("Producto matricial moderno (3.5+):",B@A)
print("Matriz transpuesta : ",C.T)
print("Determinante :" ,np.linalg.det(A))
print("Inversa de A:",np.linalg.inv(A))

 