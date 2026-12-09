"""Calcula el precio de una entrada de cine según edad y día de la semana."""

PRECIO_GENERAL = 9.0
PRECIO_REDUCIDO = 6.0
SUPLEMENTO = 1.0
DESCUENTO = 0.25

edad = int(input("Edad: "))
dia = int(input("Día de la semana (1 = lunes ... 7 = domingo): "))

if edad < 0 or dia < 1 or dia > 7:
    print("Datos no válidos")
else:
    if edad < 12 or edad > 64:
        precio = PRECIO_REDUCIDO
    else:
        precio = PRECIO_GENERAL
        if dia == 6 or dia == 7:
            precio = precio + SUPLEMENTO

    if dia == 3:
        precio = precio * (1 - DESCUENTO)

    print("Precio de la entrada:", f"{precio:.2f} €".replace(".", ","))
