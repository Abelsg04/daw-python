def analizar_calificaciones(nombre_modulo,*calificaciones):
    print(f'Nombre del modulo: {nombre_modulo} ')
    media=0
    notaMayor=0
    cont=0
    if len(calificaciones)==0:
        media = None
        notaMayor = None
        cont = 0
    else:
        for calificacion in calificaciones:
            media += calificacion
        media = media / len(calificaciones)
        for calificacion in calificaciones:
            if calificacion > notaMayor:
                notaMayor = calificacion
        for calificacion in calificaciones:
            if calificacion > 5:
                cont += 1
    return media, notaMayor, cont



media,notaMayor,cont=analizar_calificaciones('Mates',7,7,8,8,7)
print(f'Media: {media}')
print(f'Nota Mayor: {notaMayor}')
print(f'Numero de aprobados: {cont}')
print('---------------------------------')
media,notaMayor,cont=analizar_calificaciones('Mates',7,7,1,8,3)
print(f'Media: {media}')
print(f'Nota Mayor: {notaMayor}')
print(f'Numero de aprobados: {cont}')
print('---------------------------------')
media,notaMayor,cont=analizar_calificaciones('Mates')
print(f'Media: {media}')
print(f'Nota Mayor: {notaMayor}')
print(f'Numero de aprobados: {cont}')

def calcula_dias(dia=26,mes=11):
    if mes > 12 or mes <1 or dia > 30 or dia < 0:
        return -1
    else:
        diasTranscurridos = ((mes - 1) * 30) + dia
        return diasTranscurridos

print(calcula_dias())
print(calcula_dias(mes=12,dia=26))
print(calcula_dias(26,12))
print(calcula_dias(2,1))
# Yo cuento los dias desde que empezo el año