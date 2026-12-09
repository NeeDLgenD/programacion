"""Reescribe bucles sin saltos y predice el efecto de continue."""

# Parte A1: contraseña sin break
CLAVE = "python26"
intentos = 0
texto = ""

while texto != CLAVE:
    texto = input("Contraseña: ")
    intentos = intentos + 1
    if texto != CLAVE:
        print("Contraseña incorrecta")

print("Acceso concedido en el intento", intentos)

# Parte A2: menor divisor sin break
numero = int(input("Número: "))
divisor = 2

while numero % divisor != 0:
    divisor = divisor + 1

print("Menor divisor:", divisor)

# Parte B1: salida prevista: 1 3 5 7
for n in range(1, 8):
    if n % 2 == 0:
        continue
    print(n, end=" ")
print()

# Parte B2: salida prevista: Total: 12
total = 0
for n in range(1, 6):
    if n == 3:
        continue
    total = total + n
print("Total:", total)

# Parte B3: salida prevista: Consonantes: 4
consonantes = 0
for letra in "programa":
    if letra in "aeiou":
        continue
    consonantes = consonantes + 1
print("Consonantes:", consonantes)
