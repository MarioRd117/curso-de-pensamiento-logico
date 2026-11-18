print('Bienvenido a la calculaadora perruna. ¿En qué unidad ingresará la edad del perrito? ')

while True:
    unidad=input('Ingrese A para años o M para meses')
    if unidad in ['A', 'M']:
        break
    else:
        print('La unidad es incorrecta, vuelva a ingresarla')

edad_perro= int(input('Ingrese la edad del perrito'))

if unidad=='M':
    edad_perro=edad_perro/12

match edad_perro:
    case x if x <=0:
        print('La edad ingresada es inválida. Ingrese un número mayor a cero')
    case x if x <=1:
        edad_humana= edad_perro*15
    case x if x <=2:
        edad_humana= 15 + (x-1) *9
    case _:
        edad_humana= 15 + 9 + (edad_perro-2) *5

if edad_perro > 0:
    print(f'La edad equivalente en años humanos es: {round(edad_humana, 1)} años')