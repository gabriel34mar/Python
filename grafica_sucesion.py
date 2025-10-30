import matplotlib.pyplot as plt
import numpy as np


n_3=5
sucesion_3=[2+(i-1)*3 for i in range(1,n_3+1)]
print("Sucesion 3:",sucesion_3)
serie_3=sum(sucesion_3)
print("Serie 3:",serie_3)
x = list(range(1, n_3+1))
plt.plot(x,sucesion_3,color="blue",label="Grafica de la sucesion de 1-5", marker="o")
plt.axhline(0,color="black",linestyle="-")
plt.axvline(0,color="black",linewidth=".5")
plt.grid()
plt.legend()
plt.show()