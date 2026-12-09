"""Factura alineada en formato europe"""
#VARIABLES

concepto1 = 'Portatil'
unidad1 = 1
precio1 = 849.00

concepto2 = 'Raton'
unidad2 = 2
precio2 = 19.95

concepto3 = 'Monitor'
unidad3 = 2
precio3 = 189.90

IVA = 0.21

#calcular los importes

importe1 = unidad1 * precio1
importe2 = unidad2 * precio2
importe3 = unidad3 * precio3

#calcular base imponible, iva total y el total

base_imponible = importe1 + importe2 + importe3
importe_iva = base_imponible * IVA
total = base_imponible + importe_iva


print(f"{'Concepto':<8}{'Uds.':>12}{'Precio':>11}{'Importe':>13}")
print("-" * 44)
print(f"{concepto1:<8}{unidad1:>12}{precio1:>9.2f} €{importe1:>11_.2f} €".replace(".", ",").replace("_", "."))
print(f"{concepto2:<8}{unidad2:>12}{precio2:>9.2f} €{importe2:>11_.2f} €".replace(".", ",").replace("_", "."))
print(f"{concepto3:<8}{unidad3:>12}{precio3:>9.2f} €{importe3:>11_.2f} €".replace(".", ",").replace("_", "."))
print("-" * 44)
print(f"{'Base imponible':<8}{base_imponible:>28_.2f} €".replace(".", ",").replace("_", "."))
print(f"{'IVA (21 %)':<8}{importe_iva:>32_.2f} €".replace(".", ",").replace("_", "."))
print(f"{'Total':<8}{total:>34_.2f} €".replace(".", ",").replace("_", "."))

#esta todo en los apuntes, gracias javi
