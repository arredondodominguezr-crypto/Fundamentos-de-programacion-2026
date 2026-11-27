edad = int(input('¿Cuántos años tienes? '))

if 6 <= edad <= 17:
    print('Actividad física: un promedio de 60 minutos diarios, de intensidad moderada a vigorosa, principalmente aeróbica.')
elif 18 <= edad <= 64:
    print('Actividad aeróbica semanal: 150 a 300 minutos moderados o 75 a 150 minutos vigorosos, o una combinación equivalente.')
elif 65 <= edad <= 100:
    print('Para adultos mayores: 150 a 300 minutos semanales moderados o 75 a 150 minutos vigorosos, o una combinación equivalente.')
else:
    print('Edad fuera de los intervalos de esta práctica.')
