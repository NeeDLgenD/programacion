"""Realiza una división controlando los errores de entrada y divisor cero."""

try:
    dividendo = float(input("Dividendo: ").replace(",", "."))
    divisor = float(input("Divisor: ").replace(",", "."))
    resultado = dividendo / divisor
except ValueError:
    print("Error: escribe los números con cifras")
except ZeroDivisionError:
    print("Error: el divisor no puede ser 0")
else:
    print("Resultado:", f"{resultado:.2f}".replace(".", ","))
finally:
    print("Operación terminada")
