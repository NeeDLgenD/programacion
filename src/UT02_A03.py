"""Realiza operaciones aritméticas básicas con dos números reales."""

numero1 = float(input("Primer número: ").replace(",", "."))
operacion = input("Operación (+ - * /): ")
numero2 = float(input("Segundo número: ").replace(",", "."))

match operacion:
    case "+":
        resultado = numero1 + numero2
        print("Resultado:", f"{resultado:.2f}".replace(".", ","))
    case "-":
        resultado = numero1 - numero2
        print("Resultado:", f"{resultado:.2f}".replace(".", ","))
    case "*" | "x":
        resultado = numero1 * numero2
        print("Resultado:", f"{resultado:.2f}".replace(".", ","))
    case "/":
        if numero2 == 0:
            print("No se puede dividir entre 0")
        else:
            resultado = numero1 / numero2
            print("Resultado:", f"{resultado:.2f}".replace(".", ","))
    case _:
        print("Operación no válida:", operacion)
