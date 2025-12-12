def recibir_venta():
    return int(input("Ingrese cantidad vendida en el día: "))
def controlar_inventario():
    stock = 50
    punto_reposicion = 10
    registros = []
    while True:
        venta = recibir_venta()
        stock -= venta
        registros.append(f"Venta: {venta}, Stock restante: {stock}")

        if stock <= punto_reposicion:
            registros.append("Aviso de Reposición Urgente")
            break
    return registros, stock
def mostrar_resultados(datos):
    registros, stock = datos
    for r in registros:
        print(r)
    print("Stock final:", stock)


#************codigo principal***********
datos = controlar_inventario()
mostrar_resultados(datos)