"""
Sistema básico de gestión de tareas de un proyecto.

Cada tarea contiene:
- ID de tarea
- Estado
- Recurso asignado
"""

# Matriz de datos del proyecto
# Columna 0: ID de tarea
# Columna 1: Estado
# Columna 2: Recurso asignado

DATOS_PROYECTO = [
    [101, "Completado", "Ana"],
    [102, "Pendiente", "Luis"],
    [103, "En Curso", "Ana"],
    [104, "Pendiente", "Marta"]
]

# Índices de las columnas
INDICE_ID = 0
INDICE_ESTADO = 1
INDICE_RECURSO = 2


def contar_tareas_por_estado(matriz, estado_objetivo):
    """
    Cuenta cuántas tareas tienen el estado indicado.

    Args:
        matriz (list): Lista de tareas.
        estado_objetivo (str): Estado a buscar.

    Returns:
        int: Número de tareas encontradas.
    """

    if not matriz:
        raise ValueError("La matriz de tareas está vacía.")

    contador = 0

    for tarea in matriz:
        if tarea[INDICE_ESTADO] == estado_objetivo:
            contador += 1

    return contador


def obtener_asignacion_recursos(matriz):
    """
    Obtiene la lista de recursos asignados.

    Args:
        matriz (list): Lista de tareas.

    Returns:
        list: Recursos asignados.
    """

    if not matriz:
        raise ValueError("La matriz de tareas está vacía.")

    recursos = []

    for tarea in matriz:
        recursos.append(tarea[INDICE_RECURSO])

    return recursos


# Programa principal
try:
    estado_buscado = "Pendiente"

    conteo_pendientes = contar_tareas_por_estado(
        DATOS_PROYECTO,
        estado_buscado
    )

    asignaciones = obtener_asignacion_recursos(DATOS_PROYECTO)

    print(f"Número de tareas '{estado_buscado}': {conteo_pendientes}")
    print(f"Recursos asignados: {asignaciones}")

except ValueError as error:
    print(f"Error: {error}")

except Exception as error:
    print(f"Ocurrió un error inesperado: {error}")
