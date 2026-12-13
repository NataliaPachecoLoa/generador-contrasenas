# programa principal
from funciones import mostrar_menu, generar_contrasena, evaluar_contrasena, mostrar_historial

historial = []
opcion = ""
# menu
while opcion != "4":
    mostrar_menu()
    opcion = input("Elija una opcion: ")

    if opcion == "1":
        longitud = int(input("Cuantos caracteres quiere (minimo 8): "))
        if longitud < 8:
            print("Muy corta, se usaran 8 caracteres")
            longitud = 8
        mayusculas = input("Quiere mayusculas? (s/n): ")
        numeros = input("Quiere numeros? (s/n): ")
        usar_simbolos = input("Quiere simbolos? (s/n): ")
        clave = generar_contrasena(longitud, mayusculas, numeros, usar_simbolos)
        nivel, consejos = evaluar_contrasena(clave)

        print("Su contraseña es:", clave)
        print("Nivel:", nivel)
        # guardar en historial
        historial.append({"clave": clave, "nivel": nivel})
    elif opcion == "2":
        clave = input("Escriba la contraseña: ")
        nivel, consejos = evaluar_contrasena(clave)
        print("Nivel:", nivel)
        for c in consejos:
            print("-", c)

    elif opcion == "3":
        mostrar_historial(historial)
    elif opcion == "4":
        print("Gracias por usar el programa")
    else:
        print("Opcion no valida")
