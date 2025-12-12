def recibir_transaccion():
    tipo = input("Tipo de transacción (D/R) o FIN: ").upper()
    if tipo == "FIN":
        return tipo, 0
    monto = float(input("Monto: "))
    return tipo, monto
def procesar_transacciones():
    saldo = 1000
    transacciones_validas = 0
    while True:
        tipo, monto = recibir_transaccion()
        if tipo == "FIN":
            break
        if tipo == "D":
            saldo += monto
            transacciones_validas += 1
        elif tipo == "R":
            if saldo - monto >= 0:
                saldo -= monto
                transacciones_validas += 1
            else:
                print("Retiro inválido: saldo insuficiente")
    return saldo, transacciones_validas
def mostrar_resultados(resultado):
    saldo, t_validas = resultado
    print("Saldo final:", saldo)
    print("Transacciones válidas:", t_validas)



#**********codigo principal*************
resultado = procesar_transacciones()
mostrar_resultados(resultado)