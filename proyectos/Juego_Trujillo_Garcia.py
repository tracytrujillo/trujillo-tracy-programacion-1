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

 ============================================================
# Nombre del juego: Piedra, papel o tijera: Edición estilos
# Integrantes: Tracy Trujillo y Fernanda García
# Fecha: noviembre 2026
# Materia: Programación I
#
# De qué trata:
#   Jugador vs computadora. En cada ronda eliges un TIPO
#   (piedra, papel o tijera) y una de sus 3 VARIANTES.
#   Las variantes NO cambian las reglas: solo cambian el nombre,
#   el dibujo y la frase que aparece (como escoger "skin").
#   Cada victoria vale 1 punto.
#   GANAS si llegas primero a 3 puntos. PIERDES si la compu llega primero.
# ============================================================
#
# ESQUELETO: cada función dice QUIÉN la programa y QUÉ debe hacer,
# paso por paso. Borren el "pass" y escriban el código bajo cada paso.
# Los nombres y diseños son propuestas: cámbienlos si quieren.
#
# Responsables (propuesta, confirmar en la llamada):
#   Fernanda -> crear_tabla_resultados, crear_variantes, jugada_compu,
#               decidir_ganador, mostrar_marcador
#   Tracy    -> mostrar_reglas, mostrar_catalogo, mostrar_dibujo,
#               armar_frase, pedir_numero, jugar_otra_vez
#   Juntas   -> main
#
# Importante: usamos NÚMEROS (índices) para todo:
#   tipos:     0 = piedra, 1 = papel, 2 = tijera
#   variantes: 0, 1, 2 (las 3 versiones de cada tipo)
# ============================================================

import random   # para que la computadora elija al azar
import time

# ------------------------------------------------------------------------------
# #Tipos de datos y operadores
# Tipos base (list, str, int, bool) y operadores aritmeticos, relacionales y
# logicos (and, or, not) usados para controlar reglas, puntajes y flujo.
# ------------------------------------------------------------------------------
TIPOS: list[str] = ["piedra", "papel", "tijera"]


# ------------------------------------------------------------------------------
# #Funciones y #Matriz
# Funciones con def y docstring, varias con parametros y return, apoyadas en
# matrices 3x3 para resultados y variantes.
# ------------------------------------------------------------------------------
def crear_tabla_resultados() -> list[list[str]]:
    """Crea y regresa la MATRIZ 3x3 de resultados.

    Fila = tipo del jugador, columna = tipo de la compu.
    Cada celda dice "empate", "gana" o "pierde" (desde el jugador).
    """
    # Paso 1: fila de piedra -> [vs piedra, vs papel, vs tijera]
    fila_piedra = ["empate", "pierde", "gana"]
    # Paso 2: fila de papel
    fila_papel = ["gana", "empate", "pierde"]
    # Paso 3: fila de tijera
    fila_tijera = ["pierde", "gana", "empate"]
    # Paso 4: juntar las 3 filas en una lista y regresarla con return
    return [fila_piedra, fila_papel, fila_tijera]


def crear_variantes() -> list[list[str]]:
    """Crea y regresa la MATRIZ 3x3 con los nombres de las variantes.

    Fila = tipo (piedra, papel, tijera).
    Columna = variante (0, 1, 2).
    Propuesta:
        piedra: Volcanica, Granito, Cuarzo
        papel:  Papiro, Carton, Papel picado
        tijera: De jardín, Punta roma, Dorada
    """
    # Paso 1: crear una lista con las 3 piedras
    piedras = ["Volcanica", "Granito", "Cuarzo"]
    # Paso 2: crear una lista con los 3 papeles
    papeles = ["Papiro", "Carton", "Papel picado"]
    # Paso 3: crear una lista con las 3 tijeras
    tijeras = ["De jardin", "Punta roma", "Dorada"]
    # Paso 4: juntarlas en una lista (matriz) y regresarla con return
    return [piedras, papeles, tijeras]


def jugada_compu() -> list[int]:
    """Elige al azar un tipo y una variante para la compu.

    Regresa una lista [tipo, variante], los dos son números del 0 al 2.
    """
    # Paso 1: elegir el tipo al azar con random.randint(0, 2)
    tipo_azar = random.randint(0, 2)
    # Paso 2: elegir la variante al azar igual
    variante_azar = random.randint(0, 2)
    # Paso 3: regresar [tipo, variante] con return
    return [tipo_azar, variante_azar]


def decidir_ganador(
    tipo_jugador: int, tipo_compu: int, tabla: list[list[str]]
) -> str:
    """Busca en la matriz quién gano. Regresa "gana", "pierde" o "empate"."""
    # Paso 1: sacar el resultado con tabla[tipo_jugador][tipo_compu]
    resultado = tabla[tipo_jugador][tipo_compu]
    # Paso 2: regresarlo con return
    return resultado


def mostrar_marcador(ronda: int, puntos_jugador: int, puntos_compu: int) -> None:
    """Imprime la ronda y los puntos de cada quien."""
    # Paso 1: imprimir numero de ronda
    print(f"\n--- Ronda {ronda} ---")
    # Paso 2: imprimir puntos del jugador y de la compu
    print(f"Puntos Jugador: {puntos_jugador} | Puntos Compu: {puntos_compu}")


def mostrar_introduccion(variantes: list[list[str]]) -> None:
    """Muestra las reglas, variantes disponibles y condiciones de victoria o derrota."""
    print("=" * 62)
    print("   DUELO DE VARIANTES: PIEDRA, PAPEL O TIJERA")
    print("=" * 62)
    print("REGLAS:")
    print("  - Piedra (0) vence a Tijera (2).")
    print("  - Papel (1) vence a Piedra (0).")
    print("  - Tijera (2) vence a Papel (1).")
    print("  - Si ambos eligen el mismo tipo, es empate.")
    print("\nVARIANTES DISPONIBLES:")
    # #Ciclos y #Lista
    for idx_tipo, nombre_tipo in enumerate(TIPOS):
        lista_var = ", ".join(
            f"{idx_var}: {nombre_var}" for idx_var, nombre_var in enumerate(variantes[idx_tipo])
        )
        print(f"  - {nombre_tipo.capitalize()} ({idx_tipo}) -> {lista_var}")
    print("\nCOMO GANAR Y PERDER:")
    print("  - Ganas la partida si alcanzas la meta de puntos antes que la compu.")
    print("  - Pierdes la partida si la compu alcanza la meta primero.")
    print("-" * 62)


def recorrer_matriz_variantes(variantes: list[list[str]]) -> None:
    """Recorre la matriz 3x3 de variantes usando ciclos for anidados."""
    print("\nCatalogo completo de variantes (recorrido matricial):")
    # #Ciclos
    for fila in range(len(variantes)):
        for col in range(len(variantes[fila])):
            # #Condicionales
            if col == 0:
                print(f"  Tipo {TIPOS[fila].upper()}: {variantes[fila][col]}", end="")
            else:
                print(f" | {variantes[fila][col]}", end="")
        print()


# ------------------------------------------------------------------------------
# #Validacion
# Evita cierres por entradas vacias, letras donde va numero, numeros fuera de
# rango o elecciones inexistentes usando .strip() e .isdigit().
# ------------------------------------------------------------------------------
def pedir_indice_en_rango(mensaje: str, minimo: int, maximo: int) -> int:
    """Pide un número entero dentro de [minimo, maximo] validando con .isdigit()."""
    # #Ciclos
    while True:
        dato = input(mensaje).strip()
        # #Condicionales
        if dato == "":
            print("Error: no puedes dejar el campo vacio.")
            continue
        elif not dato.isdigit():
            print("Error: ingresa un numero entero valido.")
            continue

        valor = int(dato)
        if valor < minimo or valor > maximo:
            print(f"Error: el numero debe estar entre {minimo} y {maximo}.")
            continue

        return valor


def pedir_jugada_jugador(variantes: list[list[str]]) -> list[int]:
    """Solicita y valida el tipo y la variante del jugador (numeros 0..2)."""
    print("\nElige tu tipo de ataque:")
    print("  0 = Piedra | 1 = Papel | 2 = Tijera")
    tipo_sel = pedir_indice_en_rango("Tipo (0-2): ", 0, 2)

    print(f"\nElige variante de {TIPOS[tipo_sel]}:")
    # #Ciclos
    for i, nombre in enumerate(variantes[tipo_sel]):
        print(f"  {i} = {nombre}")
    variante_sel = pedir_indice_en_rango("Variante (0-2): ", 0, 2)

    return [tipo_sel, variante_sel]


# ------------------------------------------------------------------------------
# #Lista y #ContadoresYAcumuladores
# Lleva contadores/acumuladores (ronda, puntos_jugador, puntos_compu, racha)
# y una lista de historial de rondas recorrida con for.
# ------------------------------------------------------------------------------
def jugar_partida(
    tabla: list[list[str]], variantes: list[list[str]], meta_puntos: int
) -> dict[str, int | bool | list[str]]:
    """Ejecuta una partida hasta que alguien llegue a meta_puntos."""
    # #ContadoresYAcumuladores
    ronda: int = 0
    puntos_jugador: int = 0
    puntos_compu: int = 0
    racha_jugador: int = 0
    # #Lista
    historial: list[str] = []

    # #Ciclos
    while puntos_jugador < meta_puntos and puntos_compu < meta_puntos:
        ronda += 1
        mostrar_marcador(ronda, puntos_jugador, puntos_compu)

        tipo_j, var_j = pedir_jugada_jugador(variantes)
        tipo_c, var_c = jugada_compu()

        time.sleep(0.35)
        nom_j = f"{TIPOS[tipo_j].capitalize()} ({variantes[tipo_j][var_j]})"
        nom_c = f"{TIPOS[tipo_c].capitalize()} ({variantes[tipo_c][var_c]})"
        print(f"\nTu jugaste: {nom_j}  VS  Compu jugo: {nom_c}")

        resultado = decidir_ganador(tipo_j, tipo_c, tabla)

        # #Condicionales
        if resultado == "gana":
            racha_jugador += 1
            bono = 1 if racha_jugador >= 2 else 0
            ganancia = 1 + bono
            puntos_jugador += ganancia
            print(f"¡Ganas la ronda! +{ganancia} punto(s) para ti.")
            historial.append(f"Ronda {ronda}: Ganaste ({nom_j} vs {nom_c}) [+{ganancia} pts]")
        elif resultado == "pierde":
            racha_jugador = 0
            puntos_compu += 1
            print("Pierdes la ronda: +1 punto para la compu.")
            historial.append(f"Ronda {ronda}: Perdiste ({nom_j} vs {nom_c}) [+1 pt compu]")
        else:
            racha_jugador = 0
            print("Empate en la ronda: nadie suma puntos.")
            historial.append(f"Ronda {ronda}: Empate ({nom_j} vs {nom_c})")

        # #Condicionales y #Ciclos
        if puntos_jugador >= meta_puntos or puntos_compu >= meta_puntos:
            break

    gano_partida: bool = puntos_jugador >= meta_puntos and puntos_jugador > puntos_compu
    return {
        "gano_partida": gano_partida,
        "rondas": ronda,
        "puntos_jugador": puntos_jugador,
        "puntos_compu": puntos_compu,
        "historial": historial,
    }


def mostrar_cierre(resumen: dict[str, int | bool | list[str]]) -> None:
    """Muestra el resultado final de la partida y el historial de rondas."""
    print("\n" + "=" * 62)
    print("FINAL DE LA PARTIDA")
    print("=" * 62)

    # #Condicionales (operadores logicos and / or / not)
    if resumen["gano_partida"] and int(resumen["puntos_jugador"]) > int(resumen["puntos_compu"]):
        print("RESULTADO: ¡GANASTE LA PARTIDA!")
    elif not resumen["gano_partida"] or int(resumen["puntos_compu"]) > int(resumen["puntos_jugador"]):
        print("RESULTADO: PERDISTE LA PARTIDA.")

    print(
        f"Marcador final -> Jugador: {resumen['puntos_jugador']} | "
        f"Compu: {resumen['puntos_compu']} | Rondas: {resumen['rondas']}"
    )
    print("\nResumen ronda por ronda:")
    # #Lista y #Ciclos
    for registro in resumen["historial"]:  # type: ignore[union-attr]
        print(f"  - {registro}")


# ------------------------------------------------------------------------------
# #Volver a jugar y #Organizacion
# Pregunta al terminar si se desea jugar otra vez y coordina todo desde main()
# pasando variables como parametros en lugar de usar globales mutables.
# ------------------------------------------------------------------------------
def preguntar_volver_a_jugar() -> bool:
    """Pregunta si se desea jugar otra vez y valida la respuesta."""
    # #Ciclos
    while True:
        resp = input("\n¿Quieres volver a jugar? (s/n): ").strip().lower()
        # #Condicionales
        if resp in ("s", "si", "sí"):
            return True
        elif resp in ("n", "no"):
            return False
        else:
            print("Error: escribe 's' para sí o 'n' para no.")


def main() -> None:
    """Organiza el flujo del juego pasando las estructuras como parametros."""
    tabla_resultados = crear_tabla_resultados()
    variantes = crear_variantes()

    mostrar_introduccion(variantes)
    recorrer_matriz_variantes(variantes)

    # #Ciclos
    while True:
        print("\nElige a cuantos puntos será la partida:")
        print("  1. Partida rapida (a 3 puntos)")
        print("  2. Partida estandar (a 5 puntos)")
        opcion_meta = pedir_indice_en_rango("Elige 1 o 2: ", 1, 2)
        meta_puntos = 3 if opcion_meta == 1 else 5

        resumen = jugar_partida(tabla_resultados, variantes, meta_puntos)
        mostrar_cierre(resumen)

        # #Condicionales y #Ciclos
        if not preguntar_volver_a_jugar():
            print("\n¡Gracias por jugar! Nos vemos pronto.")
            break


# #Organizacion
if __name__ == "__main__":
    main()
 #-------------------------------------------------------------------------------








# ------------------------------------------------------------
# TRACY
# ------------------------------------------------------------
#arriba pondremos import time 
def escribir(texto, velocidad):
    """Imprime el texto como maquina de escribir a la velocidad indicada."""
    for letra in texto: 
        print(letra, end="", flush=True)
        time.sleep(velocidad)
    print()


def mostrar_reglas(tipos, tabla):
    #Muestra bienvenida, cómo ganar y la tabla de quién le gana a quién.

    escribir("PIEDRA, PAPEL O TIJERA:", 0.05) 
    time.sleep(1)       
    escribir("EDICIÓN PROPIEDADES" , 0.05)
    time.sleep(1)
    escribir("BIENVENID@ ¡ELIGE SABIAMENTE!" , 0.02)
    time.sleep(1.2)
    escribir("NAAA, IGUAL ES ALEATORIO...¡QUÉ TE DIVIERTAS!" , 0.05)

    print("Ganas si llegas primero que yo a los 3 puntos")
    print("Pierdes si yo llego primero...you lose I WIN ◔_◔ ")
    for fila in range(3):
             for columna in range(3):
                 print(tipos[fila], "vs", tipos [columna], ":" , tabla [fila] [columna])
    


#def mostrar_catalogo(tipos, variantes):
    """Muestra todas las variantes recorriendo la MATRIZ con for anidados.

    Ej.  PIEDRA
           1. Volcánica
           2. Granito
           3. Cuarzo
    """
    # Paso 1: for por cada tipo (recorre la LISTA tipos): imprimir el nombre
    # Paso 2: for dentro: por cada variante, imprimir número y nombre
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


def armar_frase(resultado, nombre_jugador, nombre_compu):
    """Regresa la frase creativa de la ronda según el resultado.

    Ej. "¡Tu Volcánica derritió a Dorada!"
    """
    # Paso 1: if resultado == "gana": armar frase de victoria con los nombres
    # Paso 2: elif resultado == "pierde": armar frase de derrota
    # Paso 3: else: armar frase de empate
    # Paso 4: regresar la frase con return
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
def main():
    """Organiza el juego. Todas las variables viven aquí (no globales)."""
    # Paso 1: tipos = ["piedra", "papel", "tijera"]
    # Paso 2: crear las matrices con crear_tabla_resultados() y crear_variantes()
    # Paso 3: meta = 3
    # Paso 4: mostrar_reglas(tipos, tabla)
    # Paso 5: while True (para poder jugar varias partidas):
    #   5.1: puntos_jugador = 0, puntos_compu = 0, ronda = 0
    #   5.2: while puntos_jugador < meta and puntos_compu < meta:
    #        - ronda += 1 y mostrar_marcador(...)
    #        - mostrar_catalogo(tipos, variantes)
    #        - tipo = pedir_numero("Elige tipo (1-3): ", 1, 3) - 1
    #        - variante = pedir_numero("Elige variante (1-3): ", 1, 3) - 1
    #        - mostrar_dibujo(tipo)
    #        - jugada = jugada_compu() -> tipo_c = jugada[0], variante_c = jugada[1]
    #        - imprimir qué eligió la compu y mostrar_dibujo(tipo_c)
    #        - resultado = decidir_ganador(tipo, tipo_c, tabla)
    #        - frase = armar_frase(resultado, variantes[tipo][variante],
    #                              variantes[tipo_c][variante_c]) e imprimirla
    #        - if resultado == "gana": puntos_jugador += 1
    #          elif resultado == "pierde": puntos_compu += 1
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
# - 2+ if/elif/else ............... armar_frase, mostrar_dibujo, main
# - while principal ............... main paso 5.2
# - for ........................... mostrar_reglas, mostrar_catalogo
# - break / continue .............. main 5.4 / pedir_numero
# - Contadores .................... puntos y ronda
# - Lista recorrida con for ....... tipos en mostrar_catalogo
# - Matriz con for anidados ....... tabla y variantes
# - 5+ funciones (3+ con return) .. 12 funciones; 7 con return, 3 de ellas
#                                   con parámetros (decidir_ganador,
#                                   armar_frase, pedir_numero)
# - main() y sin globales ......... main
# - import ........................ random (explicarlo en el reporte)
# - Docstrings y comentarios ...... todas las funciones
# - Validación .................... pedir_numero y jugar_otra_vez
# - Volver a jugar ................ jugar_otra_vez
# - 5+ commits en 3 días .......... hacerlos en GitHub
# - Extra opcional ................ pantalla final con turtle o pygame
# ============================================================
