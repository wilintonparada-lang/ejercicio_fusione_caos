def recibir_producto():
    precio = float(input("Precio unitario (0 para finalizar): "))
    if precio == 0:
        return 0, 0
    cantidad = int(input("Cantidad: "))
    return precio, cantidad
def calcular_compra():
    subtotal = 0
    while True:
        precio, cantidad = recibir_producto()
        if precio == 0:
            break
        subtotal += precio * cantidad
    if subtotal > 1000:
        descuento = subtotal * 0.10
        mensaje = "Se aplicó 10% de descuento"
    elif subtotal > 500:
        descuento = subtotal * 0.05
        mensaje = "Se aplicó 5% de descuento"
    else:
        descuento = 0
        mensaje = "No aplica descuento"
    total = subtotal - descuento
    return subtotal, descuento, total, mensaje
def mostrar_resultado(datos):
    subtotal, descuento, total, mensaje = datos
    print("Subtotal:", subtotal)
    print("Descuento:", descuento)
    print("Total a pagar:", total)
    print(mensaje)


#*********codigo principal***********
datos = calcular_compra()
mostrar_resultado(datos)