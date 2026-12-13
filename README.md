# 🔐 Generador Seguro de Contraseñas

Proyecto integrador de la asignatura **Lógica de Programación** (paralelo 1-CIB-1A), Universidad Internacional del Ecuador (UIDE).

## 👩‍💻 Integrante
- **Natalia Pacheco Loaiza**

**Docente:** Estefanía Heredia Jiménez
**Fecha:** 13 de diciembre de 2026

## 🎯 Objetivo del sistema
Ayudar a las personas a crear contraseñas seguras y a revisar qué tan seguras son las que ya usan. Así se reduce el riesgo de robo de cuentas, uno de los problemas de seguridad digital más comunes en la sociedad actual.

## ⚙️ Funcionalidades
| Opción | Funcionalidad | Descripción |
|---|---|---|
| 1 | Generar contraseña segura | El usuario elige la longitud (mínimo 8) y si incluye mayúsculas, números y símbolos. Los caracteres se eligen al azar. |
| 2 | Evaluar mi contraseña | Analiza una contraseña y la clasifica como **DÉBIL**, **MEDIA** o **FUERTE**, con consejos para mejorarla. Detecta contraseñas muy comunes (ej. `123456`). |
| 3 | Ver historial | Muestra las contraseñas generadas en la sesión con su nivel. |
| 4 | Salir | Termina el programa. |

Si la longitud es menor a 8 se usa 8, y si la opción no existe se avisa al usuario.

## 🗂️ Estructura del repositorio
```
generador-contrasenas/
├── main.py            # Programa principal: menú (while) y decisiones (if/elif/else)
├── funciones.py       # Librería propia con todas las funciones del sistema
├── README.md          # Este archivo
└── diagramas/
    ├── casos_uso.png      # Diagrama de funcionalidad (casos de uso)
    ├── flujo.png          # Diagrama de flujo del programa principal
    └── arquitectura.png   # Diagrama de arquitectura del sistema
```

## 📚 Contenidos de la asignatura aplicados
| Unidad | Tema | Dónde se aplica |
|---|---|---|
| 1 | Resolución de problemas y entorno (Python, VS Code) | Análisis del problema de las contraseñas débiles |
| 2 | Variables, tipos de datos, operadores, diagramas de flujo | Variables, contador de puntos y `diagramas/flujo.png` |
| 3 | Condicionales y bucles | `if/elif/else` en el menú y la evaluación; `while` en el menú; `for` para recorrer caracteres |
| 4 | Estructuras de datos y funciones | Tupla `simbolos`, lista `comunes`, historial como lista de diccionarios, funciones con parámetros y `return` de dos valores, `import` de `funciones.py` |

## ▶️ Cómo ejecutarlo
1. Tener instalado **Python 3**.
2. Abrir la carpeta del proyecto en Visual Studio Code o en una terminal.
3. Ejecutar:
```
python main.py
```

## 🖼️ Diagramas
### Casos de uso
![Casos de uso](diagramas/casos_uso.png)

### Diagrama de flujo
![Diagrama de flujo](diagramas/flujo.png)

### Arquitectura
![Arquitectura](diagramas/arquitectura.png)
