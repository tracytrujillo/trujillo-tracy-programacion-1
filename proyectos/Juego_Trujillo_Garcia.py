""" 
Juego: Piedra, papel o tijera 
Nombres: Tracy Fernanda Trujillo González y Fernanda Michelle Garcia González.
26 de noviembre de 2026

"""  

"""
Juego: piedra, papel o tijera 
Inicio, reglas claras, una forma de ganar, una forma de perder, y un final. 

Requisitos:
Juego de consola
Tipos de datos y operadores 
Condicionales (al menos 2 estructuras if/ elif / else)
Ciclos
Contadores y acumuladores
Lista
Matriz
Funciones
Organización
Libreria estandar
Documentación
Validación
Volver a jugar
Control de cambios

"""

# De qué trata:
#   Jugador vs computadora. En cada ronda eliges un TIPO
#   (piedra, papel o tijera) y una de sus 3 VARIANTES.
#   Cada variante tiene un diseño y un PODER:
#     - Fuerza: si ganas la ronda, sumas 2 puntos en vez de 1.
#     - Escudo: si pierdes la ronda, tu rival no suma punto.
#     - Suerte: si empatan, tú te llevas 1 punto.
#   La computadora también elige variante, así que también usa poderes.
#   GANAS si llegas primero a 5 puntos. PIERDES si la compu llega primero.
# ============================================================
#
# ESQUELETO: cada función dice QUIÉN la programa y QUÉ debe hacer,
# paso por paso. Borren el "pass" y escriban el código bajo cada paso.
# Los nombres y diseños son propuestas: cámbienlos si quieren.
#
# Responsables:
#   Fernanda -> crear_tabla_resultados, crear_variantes, jugada_compu,
#               decidir_ganador, calcular_puntos
#   Tracy    -> mostrar_reglas, mostrar_catalogo, mostrar_dibujo,
#               pedir_numero, jugar_otra_vez
#   Juntas   -> mostrar_marcador, main
#
# Importante: usamos NÚMEROS (índices) para todo:
#   tipos:     0 = piedra, 1 = papel, 2 = tijera
#   variantes: 0 = Fuerza, 1 = Escudo, 2 = Aleatorio
# ============================================================

import random   # para que la computadora elija al azar


# ------------------------------------------------------------
# FERNANDA
# ------------------------------------------------------------
def crear_tabla_resultados():
    """Crea y regresa la MATRIZ 3x3 de resultados.

    Fila = tipo del jugador, columna = tipo de la compu.
    Cada celda dice "empate", "gana" o "pierde" (desde el jugador).
    """
    # Paso 1: fila de piedra -> [vs piedra, vs papel, vs tijera]
    # Paso 2: fila de papel
    # Paso 3: fila de tijera
    # Paso 4: juntar las 3 filas en una lista y regresarla con return
    pass


def crear_variantes():
    """Crea y regresa la MATRIZ 3x3 con los nombres de las variantes.

    Fila = tipo (piedra, papel, tijera).
    Columna = poder (Fuerza, Escudo, Suerte).
    Propuesta:
        piedra: Volcánica, Granito, Cuarzo
        papel:  Papiro, Cartón, Papel picado
        tijera: De jardín, Punta roma, Dorada
    """
    # Paso 1: crear una lista con las 3 piedras
    # Paso 2: crear una lista con los 3 papeles
    # Paso 3: crear una lista con las 3 tijeras
    # Paso 4: juntarlas en una lista (matriz) y regresarla con return
    pass


def jugada_compu():
    """Elige al azar un tipo y una variante para la compu.

    Regresa una lista [tipo, variante], los dos son números del 0 al 2.
    """
    # Paso 1: elegir el tipo al azar con random.randint(0, 2)
    # Paso 2: elegir la variante al azar igual
    # Paso 3: regresar [tipo, variante] con return
    pass


def decidir_ganador(tipo_jugador, tipo_compu, tabla):
    """Busca en la matriz quién ganó. Regresa "gana", "pierde" o "empate"."""
    # Paso 1: sacar el resultado con tabla[tipo_jugador][tipo_compu]
    # Paso 2: regresarlo con return
    pass


def calcular_puntos(resultado, poder_jugador, poder_compu):
    """Aplica los poderes y regresa [puntos_para_jugador, puntos_para_compu].

    poder: 0 = Fuerza, 1 = Escudo, 2 = Suerte.
    """
    # Paso 1: empezar con puntos_j = 0 y puntos_c = 0
    # Paso 2: if resultado == "gana":
    #             si poder_jugador es Fuerza -> puntos_j = 2, si no -> 1
    #             PERO si poder_compu es Escudo -> puntos_j = 0
    # Paso 3: elif resultado == "pierde":
    #             lo mismo pero al revés (para la compu)
    # Paso 4: else (empate):
    #             si poder_jugador es Suerte -> puntos_j = 1
    #             si poder_compu es Suerte  -> puntos_c = 1
    # Paso 5: regresar [puntos_j, puntos_c] con return
    pass


# ------------------------------------------------------------
# TRACY
# ------------------------------------------------------------
def mostrar_reglas(tipos, poderes, tabla):
    """Muestra bienvenida, poderes y la tabla de quién le gana a quién.

    Recorre la MATRIZ de resultados con dos for anidados.
    """
    # Paso 1: imprimir bienvenida y cómo se gana y se pierde (5 puntos)
    # Paso 2: con un for, imprimir la lista de poderes y qué hace cada uno
    # Paso 3: for dentro de for: recorrer la tabla e imprimir
    #         ej. "piedra vs tijera: gana"
    pass


def mostrar_catalogo(tipos, poderes, variantes):
    """Muestra todas las variantes recorriendo la MATRIZ con for anidados.

    Ej.  PIEDRA
           1. Volcánica (Fuerza)
           2. Granito (Escudo)
           3. Cuarzo (Suerte)
    """
    # Paso 1: for por cada tipo (fila): imprimir el nombre del tipo
    # Paso 2: for dentro: por cada variante (columna), imprimir
    #         número, nombre y poder
    pass


def mostrar_dibujo(tipo):
    """Imprime el dibujo (arte con caracteres) del tipo elegido.

    Aquí va el diseño particular: un dibujo para piedra,
    otro para papel y otro para tijera.
    """
    # Paso 1: if tipo == 0: imprimir dibujo de piedra
    # Paso 2: elif tipo == 1: imprimir dibujo de papel
    # Paso 3: else: imprimir dibujo de tijera
    pass


def pedir_numero(mensaje, minimo, maximo):
    """Pide un número entre minimo y maximo y lo regresa como int.

    Sirve para elegir tipo y variante. No deja que el juego truene:
    repite la pregunta si está vacío, tiene letras o está fuera de rango.
    """
    # Paso 1: while True (se repite hasta tener respuesta válida)
    # Paso 2: texto = input(mensaje)
    # Paso 3: if texto == "" or not texto.isdigit(): avisar y continue
    # Paso 4: numero = int(texto); si es menor que minimo o mayor
    #         que maximo: avisar y continue
    # Paso 5: return numero
    pass


def jugar_otra_vez():
    """Pregunta si quiere jugar otra vez. Regresa True o False."""
    # Paso 1: pedir "s" o "n" con input() (pasar a minúsculas con .lower())
    # Paso 2: si escribe otra cosa, volver a preguntar
    # Paso 3: regresar True si es "s", False si es "n"
    pass


# ------------------------------------------------------------
# JUNTAS
# ------------------------------------------------------------
def mostrar_marcador(ronda, puntos_jugador, puntos_compu):
    """Imprime la ronda y los puntos de cada quien."""
    # Paso 1: imprimir número de ronda
    # Paso 2: imprimir puntos del jugador y de la compu
    pass


def main():
    """Organiza el juego. Todas las variables viven aquí (no globales)."""
    # Paso 1: crear las listas:
    #         tipos = ["piedra", "papel", "tijera"]
    #         poderes = ["Fuerza", "Escudo", "Suerte"]
    # Paso 2: crear las matrices con crear_tabla_resultados() y crear_variantes()
    # Paso 3: meta = 5
    # Paso 4: mostrar_reglas(...)
    # Paso 5: while True (para poder jugar varias partidas):
    #   5.1: puntos_jugador = 0, puntos_compu = 0, ronda = 0
    #   5.2: while puntos_jugador < meta and puntos_compu < meta:
    #        - ronda += 1 y mostrar_marcador(...)
    #        - mostrar_catalogo(...)
    #        - tipo = pedir_numero("Elige tipo (1-3): ", 1, 3) - 1
    #        - variante = pedir_numero("Elige variante (1-3): ", 1, 3) - 1
    #        - mostrar_dibujo(tipo)
    #        - jugada = jugada_compu() -> tipo_c = jugada[0], variante_c = jugada[1]
    #        - imprimir qué eligió la compu y mostrar_dibujo(tipo_c)
    #        - resultado = decidir_ganador(...)
    #        - puntos = calcular_puntos(resultado, variante, variante_c)
    #        - sumar puntos[0] al jugador y puntos[1] a la compu
    #        - imprimir qué pasó en la ronda
    #   5.3: if puntos_jugador >= meta: "¡GANASTE!"  else: "Perdiste"
    #   5.4: if not jugar_otra_vez(): break
    # Paso 6: mensaje de despedida (final)
    pass


main()


# ============================================================
# CHECKLIST DE REQUISITOS (dónde se cumple cada uno)
# - input() y print() ............ pedir_numero, jugar_otra_vez, todas
# - Inicio, ganar, perder, final .. mostrar_reglas, main paso 5.3 y 6
# - Números, cadenas, booleanos ... puntos, nombres, True/False
# - Aritméticos ................... ronda += 1, numero - 1, sumar puntos
# - Relacionales .................. <, >=, ==
# - Lógicos (and, or, not) ........ while de main, pedir_numero, paso 5.4
# - 2+ if/elif/else ............... calcular_puntos, mostrar_dibujo, main
# - while principal ............... main paso 5.2
# - for ........................... mostrar_reglas, mostrar_catalogo
# - break / continue .............. main 5.4 / pedir_numero
# - Contadores .................... puntos y ronda
# - Lista recorrida con for ....... poderes en mostrar_reglas
# - Matriz con for anidados ....... tabla y variantes
# - 5+ funciones (3+ con return) .. 12 funciones; 7 con return, 3 de ellas con parámetros
#                                   (decidir_ganador, calcular_puntos, pedir_numero)
# - main() y sin globales ......... main
# - import ........................ random (explicarlo en el reporte)
# - Docstrings y comentarios ...... todas las funciones
# - Validación .................... pedir_numero y jugar_otra_vez
# - Volver a jugar ................ jugar_otra_vez
# - 5+ commits en 3 días .......... hacerlos en GitHub (sáb, dom, lun...)
# - Extra opcional ................ pantalla final con turtle o pygame
# ============================================================

