# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Código: 213022
# Fase 5 - Evaluación Final POA
# Estudiante: John Cristian Lopez Daza
# Grupo: 647
# Problema 3 - Reabastecimiento de inventario

# Matriz de inventario
INVENTARIO = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 18, 12],
    ["A003", "Monitor", 3, 8],
    ["A004", "Audífonos", 0, 15],
    ["A005", "Cable HDMI", 10, 10],
    ["A006", "Memoria USB", 9, 10]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


    # Procedimiento para generar el informe
def generar_informe(inventario):
    print("=" * 50)
    print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 50)

    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo

        cantidad = calcular_pedido(stock_actual, stock_minimo)

        print(f"Artículo: {nombre}")
        print(f"Cantidad a solicitar: {cantidad} unidades")
        print("-" * 50)


        # Programa principal
if __name__ == "__main__":
    generar_informe(INVENTARIO)