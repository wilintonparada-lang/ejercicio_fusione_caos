def recibir_codigo():
    return input("Ingrese código o SALIR: ")
def controlar_accesos():
    codigo_valido = "INV-001"
    accesos_permitidos = 0
    accesos_denegados = 0
    registros = []
    while True:
        codigo = recibir_codigo()
        if codigo.upper() == "SALIR":
            break
        if codigo == codigo_valido:
            registros.append("Acceso permitido")
            accesos_permitidos += 1
        else:
            registros.append("Acceso denegado")
            accesos_denegados += 1
    return registros, accesos_permitidos, accesos_denegados
def mostrar_resultados(datos):
    registros, permitidos, denegados = datos
    print("\n--- REGISTROS ---")
    for r in registros:
        print(r)
    print("Accesos permitidos:", permitidos)
    print("Accesos denegados:", denegados)



#*************codigo principal****************
datos = controlar_accesos()
mostrar_resultados(datos)