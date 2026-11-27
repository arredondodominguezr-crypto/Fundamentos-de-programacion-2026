# Registro sencillo de tareas
asignatura = input('Materia: ').strip()
while not asignatura:
    asignatura = input('Escribe una materia válida: ').strip()

actividad = input('Nombre de la tarea: ').strip()
while not actividad:
    actividad = input('Escribe una tarea válida: ').strip()

while True:
    try:
        duracion = float(input('Horas necesarias: '))
        if duracion > 0:
            break
        print('Las horas deben ser mayores a cero.')
    except ValueError:
        print('Introduce un número válido.')

with open('tareas.txt', 'a', encoding='utf-8') as registro:
    registro.write(f'{asignatura},{actividad},{duracion}\n')

print(f'Tarea registrada: {actividad} de {asignatura}. Duración: {duracion} horas.')
