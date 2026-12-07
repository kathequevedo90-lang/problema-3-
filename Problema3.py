# Autor: Katherine Alexandra Quevedo Hernández
# Curso: Fundamentos de Programación
# Ejercicio: Problema 3 - Control de Inventario
# Descripción:
# Este programa analiza el inventario de una tienda y
# determina la cantidad que se debe solicitar para cada
# artículo cuando el stock actual es inferior al stock
# mínimo requerido.
# ---------------------------------------------------------

# Función para calcular la cantidad que se debe pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Matriz de inventario
# [Código, Nombre, Stock Actual, Stock Mínimo]
inventario = [
    ["A001", "Teclado", 8, 15],
    ["A002", "Mouse", 20, 15],
    ["A003", "Monitor", 5, 10],
    ["A004", "Impresora", 3, 8],
    ["A005", "Memoria USB", 25, 20]
]


# Encabezado del reporte
print("REPORTE DE REABASTECIMIENTO")
print("=" * 40)

# Recorrido de la matriz
for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Calcular cantidad a solicitar
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar información del artículo
    print(f"Código: {codigo}")
    print(f"Artículo: {nombre}")
    print(f"Artículo: {stock_actual}") 
          