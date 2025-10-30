import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import Axes3D

fig= plt.figure()
ax = fig.add_subplot(111, projection='3d')


#origen
v1= np.array([2,-1,4])
v2= np.array([1,3,-2])
v3= np.cross(v1,v2)

ax.quiver(0,0,0,v1[0],v1[1], v1[2], color='g',label='v1')
ax.quiver(0,0,0,v2[0],v2[1], v2[2], color='b',label='v2')
ax.quiver(0,0,0,v3[0],v3[1], v3[2], color='r',label='v3')
#limites
ax.set_xlim([-12,12])
ax.set_ylim([-12,12])
ax.set_zlim([-12,12])


ax.set_xlabel('x')
ax.set_ylabel("y")
ax.set_zlabel('z')
ax.legend()
plt.show()

