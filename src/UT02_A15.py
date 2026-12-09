"""Simula un cajero automático con control de errores propios."""

class SaldoInsuficienteError(Exception):
    """Se produce cuando se intenta retirar más dinero del disponible."""


class ImporteNoValidoError(ValueError):
    """Se produce cuando el importe es cero o negativo."""


saldo = 100.0
opcion = -1

while opcion != 0:
    print()
    print("1. Ingresar 2. Retirar 3. Consultar saldo 0. Salir")

    try:
        opcion = int(input("Opción: "))

        if opcion == 1 or opcion == 2:
            importe = float(input("Importe: ").replace(",", "."))

            if importe <= 0:
                raise ImporteNoValidoError(
                    "el importe debe ser mayor que 0"
                )

            if opcion == 1:
                saldo = saldo + importe
                print("Operación realizada")
            else:
                if importe > saldo:
                    raise SaldoInsuficienteError(
                        f"el saldo es {saldo:.2f} €".replace(".", ",")
                    )
                saldo = saldo - importe
                print("Operación realizada")

        elif opcion == 3:
            print("Saldo:", f"{saldo:.2f} €".replace(".", ","))

        elif opcion == 0:
            print("Gracias por usar el cajero")

        else:
            print("Opción no válida")

    except ImporteNoValidoError as error:
        print("Importe no válido:", error)
    except SaldoInsuficienteError as error:
        print("Saldo insuficiente:", error)
    except ValueError:
        print("Error: el importe se escribe con cifras")
