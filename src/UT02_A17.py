"""Prueba el menú de conversión con casos de equivalencia y límites."""

# Tabla de casos previstos.
# Caso | Entradas | Salida esperada | Salida obtenida | Correcto
# 1 | opción 0 | Fin del programa | Pendiente de ejecutar | -
# 2 | opción 4, 32 °F | 0,00 °C | Pendiente de ejecutar | -
# 3 | opción 5 | Opción no válida | Pendiente de ejecutar | -
# 4 | opción 1, 1 km | 0,62 millas | Pendiente de ejecutar | -
# 5 | opción 2, 1 milla | 1,61 km aprox. | Pendiente de ejecutar | -
# 6 | opción 3, -40 °C | -40,00 °F | Pendiente de ejecutar | -
# 7 | opción 3, 100 °C | 212,00 °F | Pendiente de ejecutar | -
# 8 | opción 3, 0 °C | 32,00 °F | Pendiente de ejecutar | -
# 9 | opción 1, 42,195 km | 26,22 millas aprox. | Pendiente de ejecutar | -
# 10 | opción 2, 0 millas | 0,00 km | Pendiente de ejecutar | -
# 11 | opción letra | Mensaje de error de opción | Pendiente de ejecutar | -
# 12 | opción vacía | Mensaje de error de opción | Pendiente de ejecutar | -
#
# La columna "Salida obtenida" y "Correcto" se completan después
# de ejecutar realmente cada caso.

KM_A_MILLAS = 0.621371
opcion = -1

while opcion != 0:
    print()
    print("1. Kilómetros a millas")
    print("2. Millas a kilómetros")
    print("3. Grados Celsius a Fahrenheit")
    print("4. Grados Fahrenheit a Celsius")
    print("0. Salir")

    try:
        opcion = int(input("Opción: "))

        match opcion:
            case 1:
                km = float(input("Kilómetros: ").replace(",", "."))
                millas = km * KM_A_MILLAS
                print(f"{km:.2f} km = {millas:.2f} millas".replace(".", ","))
            case 2:
                millas = float(input("Millas: ").replace(",", "."))
                km = millas / KM_A_MILLAS
                print(f"{millas:.2f} millas = {km:.2f} km".replace(".", ","))
            case 3:
                celsius = float(input("Grados Celsius: ").replace(",", "."))
                fahrenheit = celsius * 9 / 5 + 32
                print(f"{celsius:.2f} °C = {fahrenheit:.2f} °F".replace(".", ","))
            case 4:
                fahrenheit = float(input("Grados Fahrenheit: ").replace(",", "."))
                celsius = (fahrenheit - 32) * 5 / 9
                print(f"{fahrenheit:.2f} °F = {celsius:.2f} °C".replace(".", ","))
            case 0:
                print("Fin del programa")
            case _:
                print("Opción no válida")

    except ValueError:
        print("Error: introduce un número válido")
        opcion = -1
