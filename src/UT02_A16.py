"""Calcula una nómina semanal y comprueba sus condiciones con aserciones."""

PRECIO_HORA = 12.5
PRECIO_HORA_EXTRA = 18.0
HORAS_ORDINARIAS = 40
RETENCION = 15  # porcentaje

horas = int(input("Horas trabajadas: "))

# Las horas negativas son un dato de entrada no válido.
if horas < 0:
    raise ValueError("Las horas trabajadas no pueden ser negativas")

if horas > HORAS_ORDINARIAS:
    extra = horas - HORAS_ORDINARIAS
else:
    extra = 0

ordinarias = horas - extra
bruto = ordinarias * PRECIO_HORA + extra * PRECIO_HORA_EXTRA
retencion = bruto * RETENCION / 100
neto = bruto - retencion

# Aserciones solicitadas
assert ordinarias + extra == horas, "Las horas no coinciden"
assert ordinarias <= HORAS_ORDINARIAS, "Se supera la jornada ordinaria"
assert neto <= bruto, "El neto no puede superar el bruto"
assert retencion >= 0, "La retención no puede ser negativa"

print("Horas ordinarias:", ordinarias)
print("Horas extra:", extra)
print(f"Bruto: {bruto:.2f} €".replace(".", ","))
print(f"Retención: {retencion:.2f} €".replace(".", ","))
print(f"Neto: {neto:.2f} €".replace(".", ","))

# Prueba solicitada:
# Si se calcula extra = horas - HORAS_ORDINARIAS + 1,
# la aserción "Las horas no coinciden" detecta el error.
# Al ejecutar Python con -O, las aserciones se desactivan.
# Por eso el programa puede continuar con el cálculo incorrecto.
# Después se debe corregir la fórmula de extra.

# ¿Aserción o excepción?
# a) Horas negativas: excepción, porque es una entrada no válida.
# b) RETENCION cambiada por error a 150: aserción, porque detecta
#    una condición interna inesperada (neto <= bruto).
# c) "cuarenta" como horas: excepción ValueError al convertir a int.
# d) Retención negativa tras el cálculo: aserción.
# e) Retención leída por teclado igual a 120: excepción, porque
#    es un dato de entrada fuera del rango permitido.
