"""Lee números hasta introducir cero y calcula cantidad, suma y positivos."""

contador = 0
suma = 0
positivos = 0

numero = int(input("Número (0 para terminar): "))

while numero != 0:
    contador = contador + 1
    suma = suma + numero
    if numero > 0:
        positivos = positivos + 1
    numero = int(input("Número (0 para terminar): "))

print("Números leídos:", contador)
print("Suma:", suma)
print("Positivos:", positivos)

# Si el primer número es 0, el bucle no se ejecuta y los tres resultados son 0.
