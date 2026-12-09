"""Presupuesto de vallado y césped de una parcela."""
#este es el codigo antiguo
print('El codigo que va a salir ahora es el codigo antiguo:')

print("Parcela de", 32.5, "x", 18, "metros")
print("Vallado:", (32.5 * 2 + 18 * 2) * 12.75, "euros")
print("Césped:", 32.5 * 18 * 4.25, "euros")


print('El codigo que va a salir ahora es el codigo nuevo:')

#variables datos parcerla
largo = 32.5
ancho = 18
valla = 12.75
cesped = 4.25

print('la parcela son:', largo + ancho, 'metros')

#variables perimetro y area

perimetro = 2 * (largo + ancho)
area = largo * ancho

print('El perimetro de la parcela:', perimetro)
print('El area de la parcela:', area)

#variables precios

Precio_valla = valla * perimetro
Precio_cesped = area * cesped

print('El precio de la valla:', Precio_valla)
print('El precio de la cesped:', Precio_cesped)

#suma y precio final

print('El precio total es:', Precio_valla + Precio_cesped)









