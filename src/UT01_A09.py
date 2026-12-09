"""Desglose de una cantidad de segundos"""

segundos_totales = 7384

DIAS = segundos_totales // 86400
HORAS = segundos_totales // 3600
MINUTOS = (segundos_totales % 3600) // 60
SEGUNDOS = segundos_totales % 60

print(segundos_totales, "segundos son", DIAS, "dias", HORAS, "h", MINUTOS, "min", SEGUNDOS, "s")

# Comprobaciones:
# 59 segundos son 0 h 0 min 59 s
# 3600 segundos son 1 h 0 min 0 s
# 86399 segundos son 23 h 59 min 59 s


#ampliando el programa y metiendo tambien los dias
# 200000 segundos son 2 días, 7 h, 33 min y 20 s