import numpy as np
import matplotlib.pyplot as plt

x= np.linspace (-10,10,400)
y= np.sinc(x/np.pi)

plt.plot(x,y,label="F(x)=sin(x)/x")
plt.axhline(1,color="r",linestyle="--",label="limite en 0")
plt.axvline(0,color="black",linewidth=".5")
plt.title("Grafica de fx=sinx")
plt.legend()
plt.grid(True)
plt.show()
