# Conversión optimizada de ángulos para servomotores

angulos_eje_robot = [45.5, 90.2, 12.3, 179.9] * 4000


def procesar_coordenadas_servo():
    """
    Convierte los ángulos de los servomotores
    a valores enteros de forma eficiente.
    """
    return [int(angulo) for angulo in angulos_eje_robot]


resultado = procesar_coordenadas_servo()

print(resultado[:10])
