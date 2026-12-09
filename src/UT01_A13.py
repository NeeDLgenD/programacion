"""Datos de un estudiante"""

nombre = input("Ingrese su nombre: ")
edad = int(input("Ingrese su edad: "))

NEXTYEARAGE = edad + 1

nota1 = float(input("Ingrese su nota 1: ").replace(",", "."))
nota2 = float(input("Ingrese su nota 2: ").replace(",","."))
nota3 = float(input("Ingrese su nota 3: ").replace(",","."))

notas = (nota1 + nota2 + nota3) / 3
print('Nombre: ', nombre)
print('Edad: ', edad)
print('Nota1: ', nota1)
print('Nota2: ', nota2)
print('Nota3: ', nota3)

print('Hola,', nombre,'.', 'El año que viene tendras', NEXTYEARAGE, 'años.')
print('Tu nota media es', str(notas).replace(".", ","))
