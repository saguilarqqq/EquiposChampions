import numpy as np
import matplotlib.pyplot as plt

#Crear arreglo de una dimensión para nombres
datos_nombre = np.loadtxt(
    "EjercicioChampions/equiposChampions.csv",
    delimiter=",",
    skiprows=1,
    usecols=(0),
    dtype=str
)

#Crear arreglo 2D para información de partidos ganados, perdidos, empatados y los goles a favor y en contra.
datos_partidos_goles = np.loadtxt(
    "EjercicioChampions/equiposChampions.csv",
    delimiter=",",
    skiprows=1,
    usecols=(2,3,4,5,6),
    dtype=int
)

#Calcular los puntos por equipo y la diferencia de goles
puntos_por_equipo = datos_partidos_goles[:, 0] * 3 + datos_partidos_goles[:, 1]
diferencia_goles = datos_partidos_goles[:,3] - datos_partidos_goles[:,4]

#Escribir Archivo con los datos encontrados
np.savetxt(
    "EjercicioChampions/tabla_posiciones.csv",
    np.column_stack((datos_nombre, puntos_por_equipo, diferencia_goles)),
    delimiter=",",
    fmt="%s",
    header="equipos,puntos,diferencia_goles",
    comments=""
)

#Hacer la grafica de barras
plt.figure(figsize=(12,6))
plt.bar(datos_nombre, puntos_por_equipo)
plt.title("Puntos de los Equipos de la Champions")
plt.xlabel("Equipos")
plt.ylabel("Puntos")
plt.xticks(rotation=45, ha="right")
plt.tight_layout()
plt.savefig("EjercicioChampions/GraficaBarrasEquiposChampions.png")
