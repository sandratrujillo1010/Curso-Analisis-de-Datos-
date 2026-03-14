import matplotlib.pyplot as plt 
import pandas as pd

personas = pd.read_excel("datosparagraficas.xlsx")

nombres = ["Andres","Luisa","Diego","Lucia"]
edades = [21,34,26,19]
colors = ["red","blue","orange","yellow"]

genero = ["F","M"]
cantidad = [23,37]
cantidadMujeres = personas[personas["Genero"] == "F"].shape[0]
cantidadHombres = personas [personas ["Genero"] == "M"].shape[0]
cantidadExcel = [cantidadMujeres,cantidadHombres]
print(cantidadMujeres) 
plt.bar(personas["Nombre"],personas["Edad"],color=colors)
plt.title("edad por persona")
plt.xlabel("Nombres")
plt.ylabel("Edades")
plt.show()

plt.plot(nombres,edades,marker="o")
plt.title("edad por persona")
plt.xlabel("Nombres")
plt.ylabel("Edades")
plt.show()

plt.scatter(nombres,edades)
plt.title("edad por persona")
plt.xlabel("Nombres")
plt.ylabel("Edades")
plt.show()

plt.pie(cantidadExcel, labels=genero, startangle=90)
plt.title("Cantidad de personas por genero")
plt.axis("equal")
plt.show()