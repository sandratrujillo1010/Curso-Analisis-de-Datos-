import pandas as pd

notas = pd.read_excel("notas_estudiantes.xlsx")

#notas = pd.read_csv("https://docs.google.com/spreadsheets/d/1_-ziM16RYAtCFHkL6BHe2rjRChvdEQ367TbvgJK90L0/export?format=csv")

#print(notas)

#cols = ["Matematicas", "Biologia", "Sociales", "Lenguaje", "Artes"]

#for c in cols:
    #notas[c] = notas[c].astype(str).str.replace(",", ".").astype(float)


#print(notas.describe())

#print("promedio de matematicas: ",notas["Matematicas"].mean())

#print("estandar de matematicas: ",notas["Matematicas"].std())


print((notas["Genero"] == "F").sum())

print(notas.groupby("Genero").size())