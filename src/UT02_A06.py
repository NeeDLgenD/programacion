"""Permite adivinar un número aleatorio entre 1 y 100 en siete intentos."""

import random

MAX_INTENTOS = 7
numero_secreto = random.randint(1, 100)
intentos = 0
acertado = False

print("He pensado un número del 1 al 100.")

while intentos < MAX_INTENTOS and acertado == False:
    numero = int(input("Intento " + str(intentos + 1) + ": "))
    intentos = intentos + 1

    if numero == numero_secreto:
        acertado = True
    elif numero < numero_secreto:
        print("Es mayor.")
    else:
        print("Es menor.")

if acertado:
    print("¡Acertado en", intentos, "intentos!")
else:
    print("Se han agotado los intentos.")
    print("El número era", numero_secreto)
