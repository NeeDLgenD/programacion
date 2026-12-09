"""Predice y explica el orden de los mensajes con excepciones."""

# Programa 1
# Salida:
# Dividiendo entre 2
# Resultado: 5
# Fin del intento
# Dividiendo entre 1
# Resultado: 10
# Fin del intento
# Dividiendo entre 0
# No se puede dividir entre 0
# Fin del intento

for divisor in range(2, -1, -1):
    try:
        print("Dividiendo entre", divisor)
        resultado = 10 // divisor
    except ZeroDivisionError:
        print("No se puede dividir entre 0")
    else:
        print("Resultado:", resultado)
    finally:
        print("Fin del intento")


# Programa 2
# Salida:
# Inverso de 4 = 0.25
# x no es una cifra
# El 0 no tiene inverso
# Fin

for caracter in "4x0":
    try:
        numero = int(caracter)
        print("Inverso de", numero, "=", 1 / numero)
    except ValueError:
        print(caracter, "no es una cifra")
    except ZeroDivisionError:
        print("El 0 no tiene inverso")
print("Fin")


# Programa 3
# Salida antes del error:
# Inicio
# Bloque finally
# Después aparece TypeError: no se puede sumar str e int.
# No se ejecutan "Total" ni "Fin del programa", porque TypeError
# no está capturada por except ValueError.

texto = "12"
try:
    print("Inicio")
    total = texto + 5
    print("Total:", total)
except ValueError:
    print("Valor no válido")
finally:
    print("Bloque finally")
print("Fin del programa")
