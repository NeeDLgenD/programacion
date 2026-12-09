"""Juega al mejor de cinco partidas de piedra, papel o tijera."""

import random

ganadas_usuario = 0
ganadas_ordenador = 0

while ganadas_usuario < 3 and ganadas_ordenador < 3:
    usuario = int(input("1. Piedra 2. Papel 3. Tijera: "))

    while usuario < 1 or usuario > 3:
        usuario = int(input("Elige 1, 2 o 3: "))

    ordenador = random.randint(1, 3)

    match ordenador:
        case 1:
            print("El ordenador saca piedra.")
        case 2:
            print("El ordenador saca papel.")
        case 3:
            print("El ordenador saca tijera.")

    if usuario == ordenador:
        print("Empate: se repite la partida.")
    elif (usuario == 1 and ordenador == 3) or \
         (usuario == 2 and ordenador == 1) or \
         (usuario == 3 and ordenador == 2):
        print("Ganas esta partida.")
        ganadas_usuario = ganadas_usuario + 1
    else:
        print("Gana el ordenador.")
        ganadas_ordenador = ganadas_ordenador + 1

    print("Marcador (tú - ordenador):",
          ganadas_usuario, "-", ganadas_ordenador)

if ganadas_usuario == 3:
    print("¡Has ganado la serie!")
else:
    print("¡Ha ganado el ordenador!")
