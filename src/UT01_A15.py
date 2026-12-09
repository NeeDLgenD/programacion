"""Porcentaje de aprobador por grupo"""

#vamos a hacer las variables del ejercicio

grupo1 = '1.º DAW D'
matriculados1 = 30
aprobados1 = 24
porcentaje1 = aprobados1 / matriculados1 * 100

grupo2 = '1.º DAW V'
matriculados2 = 28
aprobados2 = 19
porcentaje2 = aprobados2 / matriculados2 * 100


grupo3 = '1.º ASIR'
matriculados3 = 31
aprobados3 = 27
porcentaje3 = aprobados3 / matriculados3 * 100

#ahora vamos a calcular los totales y el porcentaje

matriculadostotal = matriculados1 + matriculados2 + matriculados3
aprobadostotal = aprobados1 + aprobados2 + aprobados3
porcentajetotal = aprobadostotal / matriculadostotal * 100

#ahora haremos el codigo para hacer la tabla
print(f"{'Grupo':<8}{'Matriculados':>18}{'Aprobados':>11}{'Porcentaje':>12}")
print("-" * 49)
print(f"{grupo1:<9}{matriculados1:>17}{aprobados1:>11}{porcentaje1:>10.1f} %".replace(".", ","))
print(f"{grupo2:<9}{matriculados2:>17}{aprobados2:>11}{porcentaje2:>10.1f} %".replace(".", ","))
print(f"{grupo3:<9}{matriculados3:>17}{aprobados3:>11}{porcentaje3:>10.1f} %".replace(".", ","))
print("-" * 49)
print(f"{'Total':<8}{matriculadostotal:>18}{aprobadostotal:>11}{porcentajetotal:>10.1f} %".replace(".", ","))