import numpy as np
import matplotlib.pyplot as plt

equiposChampions = np.loadtxt (
    "equiposChampions.csv",
    delimiter=",", #Caracter que separa los valores
    skiprows=1, #Omitir la primera fila (cabecera)
)
print(equiposChampions)

