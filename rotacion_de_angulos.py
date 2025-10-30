import numpy as np
import matplotlib.pyplot as plt

#Vector Origen
V= np.array([2,1])

#definir el angulo de rotacion
angulo=np.pi/2

#matriz de rotacion de 2x2
R= np.array([[np.cos(angulo),-np.sin(angulo)],[np.sin(angulo),np.cos(angulo)]])

#Aplicar transformacion 
V_rotado=R.dot(V)
V_distancia=V_rotado-V

plt.quiver(0,0,V[0],V[1],angles="xy",scale_units="xy",scale=1,color="blue",label="V_Original")
plt.quiver(0,0,V_rotado[0],V_rotado[1],angles="xy",scale_units="xy",scale=1,color="red",label="V_rotado")
plt.quiver(V[0],V[1],V_distancia[0],V_distancia[1],angles="xy",scale_units="xy",scale=1,color="green",label="V_distancia")
plt.xlim(-5,5)
plt.ylim(-5,5)
plt.grid()
plt.legend()
plt.show()

