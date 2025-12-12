def verificar_unidad(numero):
    estado = input(f"Unidad {numero}: D=defectuosa, O=OK: ").upper()
    return estado
def procesar_lotes():
    registros = []
    defectuosas = 0
    while True:
        lote = input("\nIngrese cantidad de unidades del lote o STOP: ")
        if lote.upper() == "STOP":
            break
        lote = int(lote)
        for i in range(1, lote + 1):
            estado = verificar_unidad(i)
            if estado == "D":
                defectuosas += 1
                registros.append(f"Fallo en unidad {i}")
            else:
                registros.append(f"Unidad {i} OK")
    total_unidades = len(registros)
    porcentaje = (defectuosas / total_unidades * 100) if total_unidades else 0
    return registros, defectuosas, porcentaje
def mostrar_resultados(datos):
    regs, defectuosas, porcentaje = datos
    for r in regs:
        print(r)
    print("Unidades defectuosas:", defectuosas)
    print("Porcentaje defectos:", porcentaje)

#*************codigo principal***************
datos = procesar_lotes()
mostrar_resultados(datos)