""""Evaluación de expresiones y año bisiesto"""

# PARTE A: Evaluación de expresiones
#
# a) 5 + 3 * 2 ** 2
# Orden: potencia, multiplicación, suma.
# Resultado: 17
#
# b) (5 + 3) * 2 ** 2
# Orden: paréntesis, potencia, multiplicación.
# Resultado: 32
#
# c) 17 // 5 * 5 + 17 % 5
# Orden: división entera y módulo, multiplicación, suma.
# Resultado: 17
#
# d) -9 // 4 = -3
#    -9 % 4 = 3
# Orden: división entera y módulo.
#
# e) not 3 > 2 or 1 == 1.0
# Orden: comparaciones, not, or.
# Resultado: True
#
# f) 4 > 2 > 1
# Resultado: True
#
# g) "casa" < "Casa"
# Comparación lexicográfica de cadenas.
# Resultado: False
#
# h) 3 > 2 and "a" in "hola" or 1 / 0 > 0
# Orden: comparaciones, and, or.
# Resultado: True
# La parte del or no se evalúa porque el and ya es True.
#
# i) 2 ** -1
# Resultado: 0.5


# PARTE B: Año bisiesto

age = int(input('Que año quieres poner:'))

es_bisiesto = (age % 4 == 0 and age % 100 != 0) or age % 400 == 0

print("Año:", age)
print("¿Es bisiesto?", es_bisiesto)


#resultados

#C:\Users\adria\Desktop\mi_proyecto\.venv\Scripts\python.exe C:\Users\adria\Desktop\mi_proyecto\src\UT01_A10.py
#Que año quieres poner:2000
#Año: 2000
#¿Es bisiesto? True

#C:\Users\adria\Desktop\mi_proyecto\.venv\Scripts\python.exe C:\Users\adria\Desktop\mi_proyecto\src\UT01_A10.py
#Que año quieres poner:2024
#Año: 2024
#¿Es bisiesto? True

#C:\Users\adria\Desktop\mi_proyecto\.venv\Scripts\python.exe C:\Users\adria\Desktop\mi_proyecto\src\UT01_A10.py
#Que año quieres poner:1900
#Año: 1900
#¿Es bisiesto? false

#C:\Users\adria\Desktop\mi_proyecto\.venv\Scripts\python.exe C:\Users\adria\Desktop\mi_proyecto\src\UT01_A10.py
#Que año quieres poner:2026
#Año: 2026
#¿Es bisiesto? false