# ============================================================
# Nombre del juego: Piedra, papel o tijera: Edición Skins
# Integrantes: Tracy Trujillo y Fernanda García
# Fecha: noviembre 2026
# Materia: Programación I
#
# De qué trata:
#   Jugador vs computadora. En cada ronda eliges un TIPO
#   (piedra, papel o tijera) y una de sus 3 VARIANTES (skins).
#   Las skins NO cambian las reglas: solo cambian el nombre,
#   el dibujo y la frase que aparece.
#   Cada victoria vale 1 punto, o 2 si llevas racha de victorias.
#   Al inicio eliges partida a 3 o a 5 puntos.
#   GANAS si llegas primero a la meta. PIERDES si la compu llega primero.
# ============================================================


import random   # para que la computadora elija al azar
import time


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



def recorrer_matriz_variantes(tipos, variantes: list[list[str]]) -> None: 
    """Recorre la matriz 3x3 de variantes usando ciclos for anidados."""
    print("\nCatalogo completo de variantes (recorrido matricial):")
    # #Ciclos
    for fila in range(len(variantes)):
        for col in range(len(variantes[fila])):
            # #Condicionales
            if col == 0:
                print(f"  Tipo {tipos[fila].upper()}: {variantes[fila][col]}", end="") 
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


def pedir_jugada_jugador(tipos, variantes: list[list[str]]) -> list[int]:
    """Solicita y valida el tipo y la variante del jugador (numeros 0..2)."""
    print("\nElige tu tipo de ataque:")
    print("  0 = Piedra | 1 = Papel | 2 = Tijera")
    tipo_sel = pedir_indice_en_rango("Tipo (0-2): ", 0, 2)

    print(f"\nElige variante de {tipos[tipo_sel]}:")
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
     tipos, tabla: list[list[str]], variantes: list[list[str]], meta_puntos: int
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

        tipo_j, var_j = pedir_jugada_jugador(tipos, variantes)
        tipo_c, var_c = jugada_compu()

        time.sleep(0.35)
        nom_j = f"{tipos[tipo_j].capitalize()} ({variantes[tipo_j][var_j]})"
        nom_c = f"{tipos[tipo_c].capitalize()} ({variantes[tipo_c][var_c]})"
       
        print(f"\nTu jugaste: {nom_j}  VS  Compu jugo: {nom_c}")
        print("\nTu jugada:")
        mostrar_dibujo(tipo_j)
        print(armar_frase(tipos, tipo_j, var_j, variantes))
        print("\nJugada de la compu:")
        mostrar_dibujo(tipo_c)
        print(armar_frase(tipos, tipo_c, var_c, variantes))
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
    """Muestra bienvenida, cómo ganar y la tabla de quién le gana a quién."""

    escribir("PIEDRA, PAPEL O TIJERA:", 0.05) 
    time.sleep(1)       
    escribir("EDICIÓN SKINS" , 0.05)
    time.sleep(1)
    escribir("BIENVENID@ ¡ELIGE SABIAMENTE!" , 0.02)
    time.sleep(1.2)
    escribir("NAAA, IGUAL ES ALEATORIO...¡QUE TE DIVIERTAS!" , 0.05)

    print("Si llegas antes que yo, ganas tu")
    print("Pierdes si yo llego primero...you lose I WIN ◔_◔ ")
    for fila in range(3):
             for columna in range(3):
                 print(tipos[fila], "vs", tipos [columna], ":" , tabla [fila] [columna])
    


def mostrar_dibujo(tipo: int) -> None:
    """Imprime el dibujo del tipo elegido (0 piedra, 1 papel, 2 tijera)."""
    # #Condicionales
    if tipo == 0:
        print("   .-~~-.")
        print("  /      \\")
        print("  \\      /")
        print("   '-..-'")
    elif tipo == 1:
        print("  +------+")
        print("  |~~~~~~|")
        print("  |~~~~~~|")
        print("  +------+")
    else:
        print("  (O)   (O)")
        print("     \\ /")
        print("      X")
        print("     / \\")

def armar_frase(tipos, tipo: int, variante: int, variantes: list[list[str]]) -> str:
    """Arma y regresa la frase de entrada de la variante elegida."""
    nombre = variantes[tipo][variante]
    # #Condicionales
    if tipo == 0:
        accion = "llega a aplastar todo"
    elif tipo == 1:
        accion = "llega a envolver todo"
    else:
        accion = "llega a cortar todo"
    return f"¡{tipos[tipo].capitalize()} {nombre} {accion}!"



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
    tipos = ["piedra", "papel", "tijera"]        
    tabla_resultados = crear_tabla_resultados()
    variantes = crear_variantes()

    mostrar_reglas(tipos, tabla_resultados)          
    recorrer_matriz_variantes(tipos, variantes)

    # #Ciclos
    while True:
        print("\nElige a cuantos puntos será la partida:")
        print("  1. Partida rapida (a 3 puntos)")
        print("  2. Partida estandar (a 5 puntos)")
        opcion_meta = pedir_indice_en_rango("Elige 1 o 2: ", 1, 2)
        meta_puntos = 3 if opcion_meta == 1 else 5

        resumen = jugar_partida(tipos, tabla_resultados, variantes, meta_puntos)
        mostrar_cierre(resumen)

        # #Condicionales y #Ciclos
        if not preguntar_volver_a_jugar():
            print("\n¡Gracias por jugar! Nos vemos pronto.")
            break


# #Organizacion
if __name__ == "__main__":
    main()
