# ==========================================
# FASE 5 - FUNDAMENTOS DE PROGRAMACIÓN
# Problema 3 - Inventario y Reabastecimiento
#
# Autoría propia
# Alexander Daniel Cuadros Pallares
# ==========================================

# Matriz de artículos
inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "USB", 20, 15],
    ["A005", "Impresora", 2, 5]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Título del reporte
print("======================================")
print("REPORTE DE REABASTECIMIENTO")
print("======================================")

# Recorrer la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamar la función
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    print("Artículo:", nombre)
    print("Código:", codigo)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)
    print("----------------------------------")

print("Fin del reporte")