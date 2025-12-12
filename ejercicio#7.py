def recibir_ventas():
    return float(input("Ingrese ventas del vendedor (0 o negativo para terminar): "))
def procesar_vendedores():
    meta = 5000
    total_vendedores = 0
    cumplidos = 0
    registros = []
    while True:
        ventas = recibir_ventas()
        if ventas <= 0:
            break
        total_vendedores += 1
        if ventas >= meta:
            cumplidos += 1
            registros.append(f"Vendedor con ventas {ventas}: ¡Meta cumplida!")
        else:
            registros.append(f"Vendedor con ventas {ventas}: Meta no alcanzada")
    return registros, cumplidos, total_vendedores
def mostrar_resultados(datos):
    registros, cumplidos, total = datos
    for r in registros:
        print(r)
    print("Vendedores con meta cumplida:", cumplidos)
    print("Total vendedores procesados:", total)

#************codigo pricipal***********
datos = procesar_vendedores()
mostrar_resultados(datos)