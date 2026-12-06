
# Programa para gestionar el inventario de una agrotienda

# Matriz con los datos de los productos
# [Codigo, Nombre, Stock actual, Stock minimo]

inventario = [
    ["A001", "Alimento iniciacion", 8, 15],
    ["A002", "Alimento engorde", 20, 15],
    ["A003", "Alimento postura", 5, 12],
    ["A004", "Maiz", 10, 20],
    ["A005", "Pollos", 30, 25]
]


# Funcion para calcular la cantidad que hace falta
def calcular_faltante(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Mostrar el informe del inventario
print("===================================")
print("       INFORME DE INVENTARIO")
print("===================================")

for producto in inventario:

    codigo = producto[0]
    nombre = producto[1]
    stock_actual = producto[2]
    stock_minimo = producto[3]

    faltante = calcular_faltante(stock_actual, stock_minimo)

    print("-----------------------------------")
    print("Codigo:", codigo)
    print("Producto:", nombre)
    print("Stock actual:", stock_actual)
    print("Cantidad que se debe solicitar:", faltante)

print("-----------------------------------")
print("       FIN DEL INFORME")
print("===================================")
