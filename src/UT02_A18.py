"""Localiza y corrige el error al calcular la temperatura mínima."""

# Tabla de traza del programa original con 12, 9 y 15:
# Día | Temperatura | Mínima
# 1   | 12          | 0
# 2   | 9           | 0
# 3   | 15          | 0
#
# Causa: minima empieza en 0. Como todas las temperaturas del ejemplo
# son mayores que 0, nunca se cumple temperatura < minima.
#
# Corrección: se inicializa minima con la primera temperatura leída.
# Así se conserva la estructura del bucle y se comparan las siguientes.

dias = int(input("Número de días: "))

dia = 1
minima = float(input(f"Día {dia}: "))

dia = 2
while dia <= dias:
    temperatura = float(input(f"Día {dia}: "))
    if temperatura < minima:
        minima = temperatura
    dia += 1

print("Temperatura mínima:", minima)

# Caso que fallaba en el original: 12, 9 y 15. Resultado correcto: 9.
# Caso que ya funcionaba: -2, 4 y 1. Resultado correcto: -2.
