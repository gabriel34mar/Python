import numpy as np

# VECTORES EN R3
v1 = np.array([2, -1, 4])
v2 = np.array([1, 3, -2])
v3 = v2 + v1
print("Suma de vectores: ", v3)

v4= v1*v2
#producto punto 
v6= np.dot(v1,v2)
v7= np.cross(v1,v2)

print("Producto punto: ",v6)
print("Producto cruz", v7)

