def recibir_uso_cpu():
    return float(input("Ingrese uso de CPU (%) o valor negativo para finalizar: "))
def monitorear_cpu():
    alertas = 0
    mediciones = 0
    registros = []
    while True:
        uso = recibir_uso_cpu()
        if uso < 0:
            break
        mediciones += 1
        if uso > 90:
            registros.append("Alerta: Uso Crítico")
            alertas += 1
        else:
            registros.append(f"Uso normal: {uso}%")
    return registros, alertas, mediciones
def mostrar_resultados(datos):
    registros, alertas, mediciones = datos
    for r in registros:
        print(r)
    print("Alertas críticas:", alertas)
    print("Mediciones realizadas:", mediciones)

#************codigo principal************
datos = monitorear_cpu()
mostrar_resultados(datos)