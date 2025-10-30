import itertools
#Espacio muestral de un dado
espacio_muestral={1,2,3,4,5,6}
#Evento obtener un evento par
evento_par={2,4,6}
#Evento impar
evento_impar={1,3,5}
evento_menor={1}
evento_mayor={6}

print("espacio  muestral",espacio_muestral)
print("evento par: ",evento_par)

moneda=["C","S"]
espacio_moneda=list(itertools.product(moneda,repeat=2))
print("Espacio muestral", espacio_moneda)
espacio_2_dados=list(itertools.product(espacio_muestral,repeat=2))
print("Espacio muestral de dos dados",espacio_2_dados)

