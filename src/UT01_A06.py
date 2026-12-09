"""Identificadores y programa de partida."""

# PARTE A: Clasificación de identificadores

# Válidos y adecuados:
# precio_final: utiliza letras y guion bajo, y es descriptivo.
# PrecioFinal: es válido, aunque se recomienda snake_case en Python.
# _contador: válido; el guion bajo inicial suele indicar uso interno.
# for: NO válido como identificador, es una palabra reservada.
# anio_nacimiento: válido y descriptivo.
# MAX_ALUMNOS: válido y adecuado para una constante.
# x1: válido, aunque poco descriptivo.
# nombre-alumno: NO válido; el guion se interpreta como una resta.
# importe total: NO válido; no se permiten espacios.
# total$: NO válido; no se permite el símbolo $.
# 1er_premio: NO válido; no puede empezar por un número.
# For: válido; Python distingue mayúsculas y minúsculas.
# len: válido, pero desaconsejado porque coincide con una función incorporada.
# nombre-alumno: NO válido; contiene un guion.



# PARTE B: Programa corregido

"""Calcula el precio final de un producto con descuento."""

precio_base = 80
porcentaje_descuento = 15

descuento = precio_base * porcentaje_descuento / 100
precio_final = precio_base - descuento

print("Precio final:", precio_final)



