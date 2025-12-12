def recibir_edad():
    return int(input("Ingrese edad del participante (0 para terminar): "))
def procesar_encuesta():
    publico_objetivo = 25
    publico_limite = 45
    contador_objetivo = 0
    suma_edades = 0
    total_participantes = 0
    registros = []
    while True:
        edad = recibir_edad()
        if edad == 0:
            break
        total_participantes += 1
        suma_edades += edad
        if publico_objetivo <= edad <= publico_limite:
            contador_objetivo += 1
            registros.append(f"Participante {edad} años: Público Objetivo")
        else:
            registros.append(f"Participante {edad} años: Fuera de rango")
    promedio = suma_edades / total_participantes if total_participantes > 0 else 0
    return registros, contador_objetivo, promedio
def mostrar_resultados(datos):
    registros, objetivo, promedio = datos
    for r in registros:
        print(r)
    print("Público objetivo:", objetivo)
    print("Promedio edades:", promedio)


#************codigo principal*************
datos = procesar_encuesta()
mostrar_resultados(datos)