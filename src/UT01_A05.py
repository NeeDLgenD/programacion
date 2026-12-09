"""Tipos de datos básicos."""

# Parte A: valores y tipos de datos.

print("PARTE A: VALORES")

print(type(17))        # <class 'int'>
print(type(-3.0))      # <class 'float'>
print(type("17"))      # <class 'str'>
print(type('False'))   # <class 'str'>
print(type(False))     # <class 'bool'>
print(type(None))      # <class 'NoneType'>
print(type(1e3))       # <class 'float'>
print(type(""))        # <class 'str'>
print(type(0))         # <class 'int'>
print(type(2_500))     # <class 'int'>


# Parte B: expresiones y tipos de resultados

print("\nPARTE B: EXPRESIONES")

print(type(7 + 2))       # <class 'int'>
print(type(7 + 2.0))     # <class 'float'>
print(type(8 / 2))       # <class 'float'>
print(type("7" + "2"))   # <class 'str'>
print(type(3 * 1.5))     # <class 'float'>
print(type(True + 1))    # <class 'int'>
print(type("7" + 2))     # ERROR: TypeError


# La última expresión produce un error porque no se puede concatenar directamente una cadena (str) con un entero (int).