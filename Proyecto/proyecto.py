import pandas as pd 
proyectodatos = []
while True:
    print("menu de opciones")
    print("1.leer archivo")
    print("2. mostrar datos")
    print("3.eliminar datos nulos")
    print("4.eliminar duplicados")
    print("5.Añadir columna operacion")
    print("6.Guardar archivo procesado")
    print("7.Salir")

    opcion = int (input("Elige una de las opciones"))
    
    if opcion == 1:
     proyectodatos = pd.read_excel("Proyecto_Datos.xlsx")
    elif opcion == 2:
        print(proyectodatos)
        print(proyectodatos.isnull())
        print(proyectodatos.isnull().sum())
        print(proyectodatos.duplicated())
    elif opcion == 3:
        proyectodatos = proyectodatos.dropna()
    elif opcion == 4:
        proyectodatos = proyectodatos.drop_duplicates()
    elif opcion == 5:
        proyectodatos['ColumnaNueva'] = proyectodatos ['Vendidas'] * 0.3
    elif opcion == 6:
        proyectodatos.to_excel("archivoProcesado1.xlsx")
    elif opcion == 7:
        break
    else:
        print("Ingrese una opcion valida")