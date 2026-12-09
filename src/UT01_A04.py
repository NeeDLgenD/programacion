"""Muestra el intérprete y si es un entorno virtual."""

import sys

print('interprete:', sys.executable)
print('¿Entorno virtual?', sys.prefix != sys.base_prefix)

#C:\Users\adria\Desktop\mi_proyecto\.venv\Scripts\python.exe C:\Users\adria\Desktop\mi_proyecto\src\aaa.py
#interprete: C:\Users\adria\Desktop\mi_proyecto\.venv\Scripts\python.exe
#¿Entorno virtual? True

#Process finished with exit code 0