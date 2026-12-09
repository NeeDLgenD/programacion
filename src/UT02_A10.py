"""Muestra los números primos hasta n y calcula cifras y suma de dígitos."""

n = int(input("Primos hasta: "))

for numero in range(2, n + 1):
    es_primo = True
    divisor = 2

    while divisor < numero and es_primo:
        if numero % divisor == 0:
            es_primo = False
        divisor = divisor + 1

    if es_primo:
        print(numero, end=" ")

print()

numero = int(input("Número entero positivo: "))
copia = numero
cifras = 0
suma = 0

while copia > 0:
    digito = copia % 10
    suma = suma + digito
    cifras = cifras + 1
    copia = copia // 10

print(numero, "tiene", cifras, "cifras, que suman", suma)
