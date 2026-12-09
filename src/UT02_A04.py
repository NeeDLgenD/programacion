"""Suma los números pares hasta n y cuenta las vocales de un texto."""

n = int(input("n: "))

suma_while = 0
numero = 2
while numero <= n:
    suma_while = suma_while + numero
    numero = numero + 2
print("Suma de los pares (while):", suma_while)

suma_for = 0
for numero in range(2, n + 1, 2):
    suma_for = suma_for + numero
print("Suma de los pares (for):", suma_for)

VOCALES = "aeiouáéíóúüAEIOUÁÉÍÓÚÜ"
texto = input("Texto: ")
contador = 0

for letra in texto:
    if letra in VOCALES:
        contador = contador + 1

print("Vocales:", contador)
