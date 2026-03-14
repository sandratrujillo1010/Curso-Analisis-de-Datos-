import pandas as pd

datosexcel = pd.read_excel("notas_estudiantes.xlsx")
print("promedio biologia")
print(datosexcel["Biologia"].mean())
semana = ['lunes','martes','miercoles','jueves','viernes']
print(semana[0])
print(semana[0:3])

for elemento in semana:
    print(elemento)

notasEstudiante = [3.2,4,2,1.8,2.7]
sumatoria = 0 

for nota in notasEstudiante:
    ponderado = nota * 0.2
    print (ponderado)
    sumatoria = sumatoria + ponderado

print (sumatoria)

personas={      
     "Nombre":["jorge","ana","diego"],
     "Identificacion": ["1057","234","567"],
     "Edad": [31,28,25]
}

datospersona = pd.DataFrame(personas)
print(datospersona)
print("promedio edad: ") 
print(datospersona["Edad"].mean())
print(datospersona.keys())
print(datospersona.dtypes)