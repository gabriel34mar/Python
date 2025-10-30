import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import norm
#Ejemplo con variable aleatoria coninua 

#Parametros 
mu,sigma=20,5

#Valores Posibles 
x= np.linspace(10,30,200)
pdf= norm.pdf(x,mu,sigma)

#graficar
plt.plot(x,pdf,label="Dsitribucion normal")
plt.xlabel("Tiempo de entrega ")
plt.ylabel("Densidad de probabilidad ")
plt.title("Dsitrbucion de probabilidad de entrega de comida")
plt.legend()
plt.grid()
plt.show()
