import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Cargar datos desde un archivo CSV separado por ;
df = pd.read_csv(
    r"C:\Users\gabri\Documents\UMx\Big Data\PRIMER CUATRI\INTRO BG\parcial 2\datos_alumnos.csv",
    sep=";"
)

print("Columnas disponibles:", df.columns.tolist())
print(df.head())

# Normalizar nombres de columnas
df.columns = df.columns.str.strip().str.lower()

# Frecuencia de genero
if "genero" in df.columns:
    frecuencia_genero = df["genero"].value_counts().to_frame("frecuencia")
    frecuencia_genero["freq_relativa"] = (
        frecuencia_genero["frecuencia"] / frecuencia_genero["frecuencia"].sum()
    )
    print(frecuencia_genero)

    # Grafica de barras
    df["genero"].value_counts().plot(kind="bar", title="Distribucion de Genero")
    plt.show()

# Histograma de una columna numerica (ejemplo: promedio)
if "calificacion" in df.columns:
    df["calificacion"].plot(kind="hist", bins=10, title="Histograma de calificacion")
    plt.show()

serie= df['calificacion']
media=serie.mean()
print(media)
mediana=serie.median()
print(mediana)
moda=serie.mode().tolist()
print(moda)

#Medidas de tendedcia de dispersion
#Varianza ,Rango , desviacion estandar ,coeficiente de variacion

rango=serie.max()-serie.min()
varianza= serie.var(ddof=1)
desv_std= serie.std(ddof=1)
cv=desv_std/media #Coeficiente de variacion
print(cv)

#Medidas de posicion 
q1=serie.quantile(0.25)
q2=serie.quantile(.50)
q3=serie.quantile(.75)
print("Q1= ",q1,"Q2= ",q2,"Q3 = q3 ")
#Percentiles
print("P90: ",serie.quantile(.9))

#Formas de distrubucion
asimetria=serie.skew()
curtosis= serie.kurt()
print("Asimetria: ",asimetria)
print("Curtosis (exceso): ", curtosis)



