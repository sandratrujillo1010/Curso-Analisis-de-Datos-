import matplotlib.pyplot as plt
import pandas as pd

personas = pd.read_excel("Proyecto_Datos.xlsx")

mes = ["Agosto", "Septiembre", "Octubre", "Noviembre", "Diciembre"]
clasificaciones = ["Vendidas","Leads","","",""]
colors = ["red","blue","yellow","Green","orange"]
print(personas)
Leads = ["V", "C"]
cantidad = [55,166]
cantidadVendida = personas [personas ["Leads"] == "V"].shape[0]
cantidadCotizada = personas[personas["Leads"] == "C"].shape[0]
cantidadExcel = [cantidadVendida,cantidadCotizada]
print(cantidadVendida)
plt.bar(personas["Mes"],personas["Vendidas"], color=colors)
plt.title("Clasificacion por mes")
plt.xlabel("Mes")
plt.ylabel("Clasificacion")
plt.show()

plt.plot(personas["Mes"],personas["Vendidas"],marker="o")
plt.title("Clasificacion por mes")
plt.xlabel("Mes")
plt.ylabel("Clasificacion")
plt.show()

plt.scatter(clasificaciones,mes)
plt.title("Clasificacion por mes")
plt.xlabel("Mes")
plt.ylabel("Clasificacion")
plt.show()

plt.pie(cantidadExcel, labels=Leads, startangle=90)
plt.title("Cantidad por Leads")
plt.axis("equal")
plt.show()