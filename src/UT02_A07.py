"""Dibuja un triángulo de asteriscos y muestra las tablas del 1 al 10."""

altura = int(input("Altura: "))

for fila in range(1, altura + 1):
    for columna in range(fila):
        print("*", end="")
    print()

for tabla in range(1, 11):
    print("Tabla del", tabla)
    for numero in range(1, 11):
        resultado = tabla * numero
        print(f"{tabla:2} x {numero:2} = {resultado:4}")
    print()
