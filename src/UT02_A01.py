"""Calcula el mayor de tres números e indica su paridad y si es múltiplo de cinco."""

numero1 = int(input("Primer número: "))
numero2 = int(input("Segundo número: "))
numero3 = int(input("Tercer número: "))

if numero1 >= numero2 and numero1 >= numero3:
    mayor = numero1
elif numero2 >= numero1 and numero2 >= numero3:
    mayor = numero2
else:
    mayor = numero3

print("El mayor es", mayor)

if mayor % 2 == 0:
    print(mayor, "es par")
else:
    print(mayor, "es impar")

if mayor % 5 == 0:
    print(mayor, "es múltiplo de 5")
else:
    print(mayor, "no es múltiplo de 5")
