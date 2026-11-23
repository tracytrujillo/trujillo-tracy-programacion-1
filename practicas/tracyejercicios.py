"""
El reel 

Imprime la duracion total del reel (las transiciones van entre clips) y cuantos segundos faltan para llegar a 90.

Prueba: 10, 3, 2 -> 34 y 56

"""

#duracion = int(input("Duracion de cada clip (s) : "))
#clips = int(input("Numero de clips: "))
#transicion = int(input("Duracion de cada transicion (s) : "))

#duracion_total = (duracion * clips) + (transicion * (clips -1))
#restante = 90 - duracion_total 

#print(duracion_total)
#print(restante)

#print(f"Faltan {restante} segundos")


"""
Fotos

Imprime cuántos segundos tarda alguien en ver todo el carrusel y cuántos faltan para llegar a 60.

Prueba 8,5 -> 40 y 20

"""
#fotos = int(input("Numero de fotos: "))
#segundos = int(input("Segundos que ve cada foto: "))

#total_carrusel = fotos * segundos
#restante = 60 - total_carrusel

#print(f"Duracion total :  {total_carrusel} segundos")
#print(f"Restante para 60 : {restante} segundos")

""""
Playlist con pausas

Imprime la duracion total y cuantos segundos faltan para una hora (3600)
Prueba: 4,200, 5 -> 815 y 2785

"""

#canciones = int(input("Numero de canciones: "))
#pausa = int(input("Pausa entre canciones (s): "))
#total = 0
#for i in range (canciones):
#    duracion = int(input("Duracion de cada cancion (s): "))
#    total += duracion

#duracion_total = total + pausa * (canciones -1)
#restante = 3600 - duracion_total

#print(f"Duracion total en segundos : {duracion_total}")
#print(f"Restante en segundos : {restante} ")


#Mosaico

#ancho = int(input("Ancho en px: "))
#alto = int(input("Alto en px: "))
#bloque = int(input("Tamano del bloque en px: "))

#bloques_ancho = ancho // bloque
#bloques_alto = alto // bloque
#total_de_bloques = bloques_ancho * bloques_alto
#pixeles_sobrantes = ancho % bloque

#print(f"{bloques_ancho}\n{bloques_alto}\n{total_de_bloques}\n{pixeles_sobrantes}")



#Comparaciones

#bpm = int(input("BPM: "))
#duracion = int(input("Duracion en segundos: "))

#rapida = bpm >= 120
#duracion_mayor = duracion > 180
#bpm_par = bpm % 2 == 0

#print(f"{rapida}\n{duracion_mayor}\n{bpm_par}")



# ¿Entra en la playlist?

#canciones = int(input("Numero de canciones: "))
#minutos = int(input("Duracion total en minutos: "))
#explicito = input("¿Tiene contenido explicito? (s/n) : ")


#if canciones > 20 or minutos > 60:
#   print("Es demasiado larga")
#elif explicito == "s": 
#  print("Entra, pero es explicita")
#else: 
#  print("Entra, a la playlist")


#def precio_final(precio, descuento):

#  con_descuento = precio - precio * descuento / 100
#  total = con_descuento * 1.16
#  return total

#precio = int(input("Ingresa el precio del producto: "))
#descuento = int(input("Ingresa el descuento (%) :  "))

#resultado = precio_final(precio, descuento)
#print(f"${resultado:.2f}")


#notas = [
#  [90, 80, 70],
 # [100, 60, 85]
#]

#total = 0
#reprobadas = 0 

#for fila in notas:
#    for nota in fila: 
#        total += nota
   #     if nota < 70:
   #        reprobadas += 1

#print(total)
#print(reprobadas)


#import math
#numero =int(input("Numero: "))
#raiz = math.sqrt(numero)
#arriba = math.ceil(numero / 3)
#print(raiz)
#print(arriba)

import random
secreto = random.randint(1,5)
intento = int(input("Adivina un numero del 1 al 5: "))

if intento == secreto:
  print("GANASTE")
else:
  print(f"Era el {secreto}")

