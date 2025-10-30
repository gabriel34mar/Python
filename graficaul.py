import matplotlib.pyplot as plt
import numpy as np

x=np.linspace(-5,5,200)
y=x**2 + 3*x +2
yd=2*x+3

plt.plot(x,y,label="x^2+3x+2",color="b")
plt.plot(x,yd,label="F'(x)=2x+3",color="red")

plt.axhline(0,color="r",linestyle="--",label="limite en 0")
plt.axvline(0,color="black",linewidth=".5")
plt.grid()
plt.legend()
plt.show()

