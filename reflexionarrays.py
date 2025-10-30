import numpy as np
import  matplotlib.pyplot as plt

#vector original
v= np.array([2,1])

#reflexion respecto al eje x
Ref = np.array([[1,0],[0,-1]])

V_reflexion=Ref.dot(v)

plt.quiver(0,0,v[0],v[1],angles="xy",scale_units="xy",scale=1,color="blue",label="V_Original")
plt.quiver(0,0,V_reflexion[0],V_reflexion[1],angles="xy",scale_units="xy",scale=1,color="red",label="V_reflexion")
plt.xlim(-5,5)
plt.ylim(-5,5)
plt.grid()
plt.legend()
plt.show()
