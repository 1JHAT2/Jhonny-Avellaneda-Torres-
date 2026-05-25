# Fase 5 - Problema 1
# Clasificación de compromiso de clientes

# Matriz de datos
# [ID Cliente, Duración, Clics]

sesiones = [
    [101, 250, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 300, 15],
    [105, 50, 7]
]

# Función para clasificar
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Título del reporte
print("REPORTE DE COMPROMISO")
print("----------------------")

# Recorrer matriz
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    resultado = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Duración:", duracion)
    print("Clics:", clics)
    print("Clasificación:", resultado)
    print("----------------------")
