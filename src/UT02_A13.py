"""Lee tres notas válidas y muestra la media."""

def leer_nota():
    """Pide una nota entre 0 y 10 y la devuelve."""
    valida = False

    while not valida:
        texto = input("Nota (0-10): ")
        try:
            nota = float(texto.replace(",", "."))
            if nota < 0 or nota > 10:
                print("La nota debe estar entre 0 y 10.")
            else:
                valida = True
        except ValueError:
            print(texto, "no es un número.")

    return nota


print("Notas de las tres actividades")
nota1 = leer_nota()
nota2 = leer_nota()
nota3 = leer_nota()

media = (nota1 + nota2 + nota3) / 3
print("Nota media:", f"{media:.2f}".replace(".", ","))
