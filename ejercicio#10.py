def recibir_horas():
    return int(input("Horas extra del empleado (negativo para terminar): "))
def calcular_bonificaciones():
    tarifa_baja = 10
    tarifa_alta = 15
    total_bonificacion = 0
    empleados_bonificados = 0
    while True:
        horas = recibir_horas()
        if horas < 0:
            break
        empleados_bonificados += 1
        if horas > 5:
            bonificacion = horas * tarifa_alta
        else:
            bonificacion = horas * tarifa_baja
        total_bonificacion += bonificacion
        print(f"Bonificación del empleado: {bonificacion}")
    return total_bonificacion, empleados_bonificados
def mostrar_resultados(datos):
    total, empleados = datos
    print("Total pagado en bonificaciones:", total)
    print("Empleados bonificados:", empleados)

#*************codigo principal**********
datos = calcular_bonificaciones()
mostrar_resultados(datos)