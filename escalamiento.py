import numpy as np 
import matplotlib.pyplot as plt

#Vector inicial 
V= np.array ([2,1])

#Matriz de escalamiento
S= np.array([[2,0],[0,3]])

#Transformacion
V_scaled = S.dot(V)

#Graficar
plt.quiver(0,0,V[0],V[1],angles="xy",scale_units="xy",scale=1,color="blue",label="V_Original")
plt.quiver(0,0,V_scaled[0],V_scaled[1],angles="xy",scale_units="xy",scale=1,color="green",label="V_scaled")

plt.xlim(0,10)
plt.ylim(0,10)
plt.grid()
plt.legend()
plt.show()


