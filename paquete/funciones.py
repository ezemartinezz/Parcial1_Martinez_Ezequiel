

centros = ["Buenos Aires", "San Juan", "Jujuy", "Neuquén"]

insumos = ["Guantes descartables", "Mascarillas quirúrgicas", "Jeringas", "Alcohol en gel", "Test rápidos"]


"""
Cargar stock de insumos
● Una función para ingresar la cantidad disponible de cada insumo en cada centro logístico.
● Una vez cargada, debe mostrarse por consola.
● Los datos se guardarán en una matriz donde:
○ Filas → hospitales
○ Columnas → insumos
"""

def cargar_stock(centros, insumos):

    matriz = [[0,0,0,0,0],
              [0,0,0,0,0],
              [0,0,0,0,0],
              [0,0,0,0,0],
              [0,0,0,0,0]]
    
    for i in range(len(centros)):
        print(f"Estos son los centros {centros[i]}")
        
        for j in range(len(insumos)):
            print(f"{insumos[j]}")

            carga = int(input("Ingrese la cantidad de insumos: "))

            matriz[i][j] = carga

    return matriz

matriz_cargada = cargar_stock(centros, insumos)

"Mostrar centros con más de 10000 unidades en stock total"

"Mostrar insumos con más de 7000 unidades en stock total"

"Centro con mayor cantidad de cada insumo"

def mayor_cantidad_insumos(matriz_cargada, centros):

    for j in range(len(matriz_cargada)):
        total = 0
        for i in range(len(matriz_cargada[j])):

            total = total + matriz_cargada[j][i]

        print(f"El total de insumos es de {total}, en este centro {centros[i]}  ")

mayor = mayor_cantidad_insumos(matriz_cargada, centros)

"""
Registrar ventas de insumos
● Permitir el ingreso aleatorio(distribuido) de ventas en una segunda matriz.
● Por cada venta, el usuario indica:
○ Centro logístico
○ Tipo de insumo
○ Cantidad vendida
● Se descuenta automáticamente del stock.
● Parámetro opcional: lista de precios por unidad.
○ Si no se especifica, se asume un precio de $500 por unidad.
, precio:500
"""

def registro_ventas(centros, insumos):

    segunda_matriz = [[0,0,0,0,0],
              [0,0,0,0,0],
              [0,0,0,0,0],
              [0,0,0,0,0],
              [0,0,0,0,0]]
    
    for i in range(len(centros)):
        print(f"Estos son los centros: Buenos Aires, San Juan, Jujuy y Neuquén  ")
        center = input("Ingrese el centro: ")

        for j in range(len(insumos)):
            print(f"{insumos[j]}")

            carga = int(input("Ingrese la cantidad de insumos: "))

    segunda_matriz[i] = center
    segunda_matriz[j] = carga

    return segunda_matriz


registro_ventas(centros, insumos)




