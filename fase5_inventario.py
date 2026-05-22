# =====================================================
# SISTEMA DE AUDITORÍA DE INVENTARIO
# leydy carolina martinez gomez
# =====================================================
# MATRIZ DEL INVENTARIO
# [Código, Nombre, Stock Actual, Stock Mínimo]
# =====================================================
inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 3, 8],
    [104, "Impresora", 7, 7],
    [105, "Memoria USB", 2, 12]
]
# =====================================================
# ARREGLO PARA GUARDAR LOS PEDIDOS
# =====================================================
pedidos = []

# =====================================================
# FUNCIÓN
# Calcula la cantidad exacta a pedir
# =====================================================

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0
# =====================================================
# PROCEDIMIENTO
# Mostrar inventario actual
# =====================================================

def mostrar_inventario():

    print("\n===== INVENTARIO ACTUAL =====\n")

    for articulo in inventario:

        print("Código:", articulo[0])
        print("Artículo:", articulo[1])
        print("Stock Actual:", articulo[2])
        print("Stock Mínimo:", articulo[3])
        print("----------------------------------")

# =====================================================
# PROCEDIMIENTO
# =====================================================

def generar_pedidos():

    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        # Llamado de la función
        cantidad = calcular_pedido(stock_actual, stock_minimo)

        # Guardar solo artículos que necesitan pedido
        if cantidad > 0:

            pedidos.append([
                codigo,
                nombre,
                cantidad
            ])


# =====================================================
# PROCEDIMIENTO
# Mostrar lista de pedidos
# =====================================================

def mostrar_pedidos():

    print("\n===== LISTA DE REABASTECIMIENTO =====\n")

    if len(pedidos) == 0:

        print("No hay artículos para reabastecer.")

    else:

        for pedido in pedidos:

            print("Código:", pedido[0])
            print("Artículo:", pedido[1])
            print("Cantidad a pedir:", pedido[2])
            print("----------------------------------")


# =====================================================
# PROCEDIMIENTO PRINCIPAL
# =====================================================

def main():

    mostrar_inventario()

    generar_pedidos()

    mostrar_pedidos()

# =====================================================
# INICIO DEL PROGRAMA
# =====================================================
main()
