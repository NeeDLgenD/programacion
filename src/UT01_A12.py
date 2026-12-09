
"""Calcula la cuota mensual y los intereses totales de un préstamo.

Utiliza el sistema de amortización francés para calcular la cuota
mensual a partir del capital, el interés anual y el plazo en años.
"""
# Parte A
capital = 12000
interes_anual = 4.5
age = 5

# Convierte el interés anual porcentual en un interés mensual decimal.
interes_mensual = interes_anual / 100 / 12

# Convierte el plazo del préstamo de años a meses.
numero_meses = age * 12

# Calcula la cuota mensual mediante la fórmula de amortización francesa.
cuota_mensual = capital * interes_mensual / (1 - (1 + interes_mensual) ** -numero_meses)

# Calcula el importe total que se pagará durante todo el prestamo.
importe_total = cuota_mensual * numero_meses

# Muestra la cuota mensual y los intereses totales del préstamo.
print(cuota_mensual)
print(importe_total - capital)

# Parte B

# Reescribe los comentarios del programa del triangulo

base = 7
altura = 4

# Calcula el área multiplicando la base por la altura y dividiendo entre dos.
area = base * altura / 2

# Muestra el resultado del cálculo.
print(area)