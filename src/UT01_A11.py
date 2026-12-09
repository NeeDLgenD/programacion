"""CONVERSIONES DE TIPO Y TEMPERATURA FAHRENHEIT"""

# Parte A: predicciones
# a) 20
print(int("15") + 5)

# b) 7
print(int(7.8))

# c) -7
print(int(-7.8))

# d) 2.5
print(float("2.50"))

# e) '333'
print(str(3) * 3)

# f) 4
print(round(4.5))

# g) 6
print(round(5.5))

# h) 3.142
print(round(3.14159, 3))

# i) 2.5
print(True + True + 0.5)

# j) True
print(bool("0"))

# k) ValueError
# print(int("7.0"))

# l) ValueError
# print(float("1,5"))


# Parte B: Celsius a Fahrenheit
texto = input("Temperatura en ºC: ") #esto nos sirve para preguntar al usuario que temperatura quiere coger
celsius = float(texto)
fahrenheit = celsius * 9 / 5 + 32

print(fahrenheit)
