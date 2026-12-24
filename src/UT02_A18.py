"""
Calcula la temperatura mínima registrada a lo largo de varios días.

Ejercicio:
    Localiza y corrige el error al calcular la temperatura mínima.

Diagnóstico del error original:
    - Traza con entradas [12, 9, 15] (inicializando `minima = 0`):
        Día | Temperatura | Mínima
        1   | 12          | 0
        2   | 9           | 0
        3   | 15          | 0
    - Causa: `minima` arrancaba en `0`. Si todas las lecturas son positivas,
      `temperatura < minima` nunca se cumple y el resultado queda en `0`.

Corrección aplicada:
    Se lee el día 1 como valor inicial de `minima` y el bucle `while`
    recorre desde el día 2 hasta `dias`, manteniendo la estructura original.

Casos de prueba:
    - Fallaba antes: [12, 9, 15] -> 9
    - Ya funcionaba: [-2, 4, 1] -> -2

Limitación conocida:
    Asume `dias >= 1`; si `dias <= 0`, `input()` del día 1 se ejecuta igual
    y el programa no contempla un conjunto vacío.
"""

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
