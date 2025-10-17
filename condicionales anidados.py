# notas de estudiantes

nota = float(input('ingrese su nota'))

if nota >= 0 and nota <= 2.9:
    print('deficiente')
elif nota >= 3 and nota <= 3.9:
    print('bueno')
else:
    print('excelente')


# ejercicio condicionales anadida

numero1 = int(input('ingrsa un numero'))
numero2 = int(input('ingrsa un numero'))
numero3 = int(input('ingrsa un numero'))

if numero1 > numero2 > numero3:
    print('numero 1 es mayor')
elif numero2 > numero1  and numero2 > numero3:
    print('numero 2 es mayor')
else:
    print('numero 3 es mayor')