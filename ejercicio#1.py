def recibir_calificacion():
    return int(input("Ingrese calificación (1-5) o 0 para finalizar: "))
def procesar_calificaciones():
    total_pedidos = 0
    suma_calificaciones = 0
    excelentes = 0
    while True:
        cal = recibir_calificacion()
        if cal == 0:
            break
        if 1 <= cal <= 5:
            total_pedidos += 1
            suma_calificaciones += cal
            if cal == 5:
                excelentes += 1
        else:
            print("Calificación inválida.")
    if total_pedidos > 0:
        promedio = suma_calificaciones / total_pedidos
    else:
        promedio = 0
    return total_pedidos, suma_calificaciones, promedio, excelentes
def mostrar_resultados(resultados):
    total, suma, promedio, excelentes = resultados
    print("Total pedidos:", total)
    print("Suma de calificaciones:", suma)
    print("Promedio:", promedio)
    print("Pedidos excelentes:", excelentes)


#***************codigo principal************
resultados = procesar_calificaciones()
mostrar_resultados(resultados)