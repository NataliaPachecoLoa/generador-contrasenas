# funciones del programa
import random
import string

# simbolos permitidos
simbolos = ("!", "@", "#", "$", "%", "&", "*", "?")
comunes = ["123456", "12345678", "password", "qwerty", "admin", "abc123"]

def mostrar_menu():
    print("")
    print("===== GENERADOR DE CONTRASEÑAS =====")
    print("1. Generar contraseña")
    print("2. Evaluar contraseña")
    print("3. Ver historial")
    print("4. Salir")


def generar_contrasena(longitud, mayusculas, numeros, usar_simbolos):
    caracteres = string.ascii_lowercase
    if mayusculas == "s":
        caracteres = caracteres + string.ascii_uppercase
    if numeros == "s":
        caracteres = caracteres + string.digits

    if usar_simbolos == "s":
        for s in simbolos:
            caracteres = caracteres + s
    # se arma la clave al azar
    clave = ""
    for i in range(longitud):
        clave = clave + random.choice(caracteres)
    return clave

def evaluar_contrasena(clave):
    puntos = 0
    consejos = []
    if len(clave) >= 8:
        puntos = puntos + 1
    else:
        consejos.append("Use minimo 8 caracteres")

    tiene_mayuscula = False
    tiene_numero = False
    tiene_simbolo = False
    for letra in clave:
        if letra.isupper():
            tiene_mayuscula = True
        if letra.isdigit():
            tiene_numero = True
        if letra in simbolos:
            tiene_simbolo = True
    if tiene_mayuscula:
        puntos = puntos + 1
    else:
        consejos.append("Agregue mayusculas")
    if tiene_numero:
        puntos = puntos + 1
    else:
        consejos.append("Agregue numeros")

    if tiene_simbolo:
        puntos = puntos + 1
    else:
        consejos.append("Agregue simbolos como ! @ # $")

    # contraseñas comunes
    if clave in comunes:
        puntos = 0
        consejos.append("Esta contraseña es muy comun, cambiela")
    if puntos == 4:
        nivel = "FUERTE"
    elif puntos >= 2:
        nivel = "MEDIA"
    else:
        nivel = "DEBIL"
    return nivel, consejos



def mostrar_historial(historial):
    if len(historial) == 0:
        print("Todavia no hay contraseñas")
    else:
        print("----- HISTORIAL -----")
        for registro in historial:
            print(registro["clave"], "- nivel:", registro["nivel"])
        print("Total:", len(historial))
