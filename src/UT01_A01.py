"""UT01_A01. Bloques de un programa y estilo PEP 8."""

# Parte A

# PROGRAMA 1
# Línea 1: Cadena de documentación del módulo.
# Línea 3: Bloque de constantes.
# Líneas 5-7: Bloque de instrucciones principales.
# No aparecen: bloque de importaciones ni estructura main.


# PROGRAMA 2
# Línea 1: Cadena de documentación del módulo.
# Línea 3: Bloque de importaciones.
# Línea 5: Bloque de constantes.
# Línea 7: Inicio del bloque principal (main).
# Líneas 8-11: Bloque de instrucciones principales.
# No aparecen otros bloques necesarios para este programa.


# PROGRAMA 3
# Línea 1: Cadena de documentación del módulo.
# Línea 3: Bloque de importaciones.
# Línea 5: Bloque de constantes.
# Línea 7: Inicio del bloque principal (main).
# Líneas 8-9: Bloque de instrucciones principales.
# No aparecen otros bloques necesarios para este programa.


# ============================================================
# PARTE B. PROGRAMA 4 CORREGIDO
# ============================================================

# Modificación 1: Se añade la cadena de documentación.
# Modificación 2: Se añaden espacios según PEP 8.
# Modificación 3: Se corrige la condición de entrada al main.
# Modificación 4: Se corrige la indentación usando cuatro espacios.
# Modificación 5: Se cambia Area por area para seguir PEP 8.
# Modificación 6: Se corrige el formato de la instrucción print().

"""Calcula el área de un círculo."""

import math

RADIO = 3


if __name__ == "__main__":
    area = math.pi * RADIO ** 2
    print("Área:", area)
```

# Modificación para comprobar las diferencias de Git