n=10
sucesion=[3*i+1 for i in range(1,n+1)]
print("Primeros 10 numeros de una sucesion",sucesion)
n_2=15
sucesion_2=[2*3**(i-1) for i in range(5,n_2+1)]
print("Sucesion 2 del 5 al 15: ",sucesion_2)
serie_1=sum(sucesion)
print("suma de la sucesion 1= serie : ",serie_1)
serie_2=sum(sucesion_2)
print("Suma de la serie 2: ",serie_2)

d=3
n_3=5
sucesion_3=[2+(i-1)*d for i in range(1,n_3+1)]
print("Sucesion 3:",sucesion_3)
serie_3=sum(sucesion_3)
print("Serie 3:",serie_3)
