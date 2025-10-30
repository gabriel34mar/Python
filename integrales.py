import numpy as np
import matplotlib.pyplot as plt

X = np.linspace(-2,2,100)
Y= X**2
plt.plot(X,Y,label="f(X)=x**2")
plt.fill_between(X,Y,alpha=0.3,color="skyblue",label="Area bajo la curva")
plt.axhline(0,color="black",linewidth=.5)
plt.axvline(0,color="black",linewidth=.5)
plt.legend()
plt.title("integral definida area bajo la curva ")
plt.show()

