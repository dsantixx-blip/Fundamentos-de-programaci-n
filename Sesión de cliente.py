# Matriz: [ID Cliente, Duración en segundos, Eventos Clics]
sesiones = [
    [101, 200, 10],
    [102, 45, 5],
    [103, 120, 6],
    [104, 300, 12],
    [105, 80, 2]
]

# Función para clasificar compromiso
def clasificar_compromiso(duracion, clics):
    if duracion > 180 and clics > 8:
        return "Alto"
    elif duracion < 60 or clics < 3:
        return "Bajo"
    else:
        return "Medio"

# Generar informe
print("INFORME DE COMPROMISO DE SESIONES")
print("---------------------------------")

for sesion in sesiones:
    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("ID Cliente:", id_cliente, "- Clasificación:", clasificacion)