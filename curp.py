# Ejercicio de cadenas; no genera una CURP oficial.
nombre = input('Nombre: ')
paterno = input('Apellido paterno: ')
materno = input('Apellido materno: ')
fecha = input('Fecha de nacimiento (aaaa/mm/dd): ')
sexo = input('Sexo (H/M): ')
estado = input('Clave del estado (2 letras): ')

letras = paterno[:2] + materno[:1] + nombre[:1]
fecha_corta = fecha[2:4] + fecha[5:7] + fecha[8:10]
clave = letras + fecha_corta + sexo + estado
print('Clave de práctica:', clave.upper())
