import matplotlib.pyplot as plt
import itertools as tls
espacio_muestral=[(i,j) for i in range(1,7) for j in range (1,7)]
evento=[(i,j) for (i,j) in espacio_muestral if i+j == 7]
evento_10=[(i,j) for (i,j) in espacio_muestral if i+j == 10]
X= [i for (i,j) in espacio_muestral]
Y=[j for (i,j) in espacio_muestral]
print("EM :",espacio_muestral)
print("Evento: ", evento)

#Destacar el evento 7
X_evento = [i for (i,j) in evento]
Y_evento = [j for (i,j) in evento]
X_evento_10 = [i for (i,j) in evento_10]
Y_evento_10 = [j for (i,j) in evento_10]

plt.scatter(X,Y, color="gray", label="Espacio muestral")
plt.scatter(X_evento,Y_evento,color="red", label="Evento suma 7")
plt.scatter(X_evento_10,Y_evento_10,color="blue", label="Evento suma 10")
plt.xlabel("Dado 1")
plt.ylabel("Dado 2")
plt.title("Espacio muestral y un evento en un lanzamiento de dados")
plt.legend()
plt.grid()
plt.show()
