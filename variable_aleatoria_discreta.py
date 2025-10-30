import numpy as np
#Espacio muestral
valores=np.array([1,2,3,4,5,6])

#Probabilidad uniforme 
probabilidades= np.full(6,1/6)

#Mostrar la distribucion
for v,p in zip(valores, probabilidades):
    print(f"P(X={v})={p:.2f}")
    
