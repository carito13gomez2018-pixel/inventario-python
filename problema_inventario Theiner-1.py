# Datos del inventario #theiner murcia galindo. problema #4
INVENTARIO = [
    {"producto": "Camisa Casual", "stock": 12, "ventas_prom": 5},
    {"producto": "Pantalón Denim", "stock": 4, "ventas_prom": 8},
    {"producto": "Chaqueta Lona", "stock": 8, "ventas_prom": 3}
]

STOCK_MINIMO_SEGURIDAD = 10


def calcular_pedido(stock_actual, stock_minimo):
    """
    Calcula la cantidad a pedir según el stock mínimo.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def clasificar_prioridad(stock):
    """
    Asigna la prioridad del pedido según el stock.
    """
    if stock < 5:
        return "Alta"
    elif 5 <= stock < 10:
        return "Media"
    else:
        return "Baja"


def generar_informe_inventario(data):
    """
    Genera un informe del inventario con prioridad y cantidad a pedir.
    """
    for item in data:
        try:
            nombre = item["producto"]
            stock_actual = item["stock"]

            cantidad_a_pedir = calcular_pedido(stock_actual, STOCK_MINIMO_SEGURIDAD)
            prioridad = clasificar_prioridad(stock_actual)

            print(f"Producto: {nombre} | Prioridad: {prioridad} | Pedir: {cantidad_a_pedir}")

        except Exception as e:
            print(f"Error procesando {item}: {e}")


# Ejecutar programa
generar_informe_inventario(INVENTARIO)
input("Presiona Enter para salir...")