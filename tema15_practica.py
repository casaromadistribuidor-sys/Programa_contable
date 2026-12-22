def calcular_total_con_impuestos(precio, cantidad, descuento=0, impuesto=21):
    subtotal = precio * cantidad
    if descuento > 0 :
        subtotal_con_descuento = subtotal - ((subtotal * descuento) / 100)
        total = subtotal_con_descuento + ((subtotal_con_descuento * impuesto) / 100)
        return total
    else:
        total = subtotal + ((subtotal * impuesto) / 100)
        return total

def mostrar_recibo_detallado(nombre, precio, cantidad, descuento=0, impuesto=21):
    print("\n=== RECIBO DETALLADO ===")
    print(f"Producto: {nombre}")
    print(f"Precio unitario: ${precio:.2f}")
    print(f"Cantidad: {cantidad}")
    subtotal = precio * cantidad
    print(f"Subtotal: ${subtotal:.2f}")
    total_descuento = 0 - ((subtotal * descuento) / 100)
    print(f"Descuento ({descuento}%): {total_descuento:.2f}")
    descuento_aplicado = subtotal - ((subtotal * descuento) / 100)
    print(f"Subtotal con descuento: ${descuento_aplicado:.2f}")
    total_impuesto = (descuento_aplicado * impuesto) / 100
    print(f"Impuesto: ({impuesto}%): ${total_impuesto:.2f}")
    #total = descuento_aplicado + total_impuesto
    #print(f"TOTAL A PAGAR: ${total:.2f}")

print("\n=== DATOS DEL PRODUCTO ===")
nombre = input("Nombre del producto: ")
precio = float(input(f"Precio unitario de {nombre}: "))
cantidad = int(input("Cantidad del producto: "))
tiene_descuento = input("¿Tiene descuento (si/no)? ").lower() == "si"
descuento = 0
if tiene_descuento :
    descuento = int(input("¿Cuanto es el descuento?: "))
    print(f"Porcentaje de descuento: {descuento}%")
impuesto = int(input("¿Impuesto diferente al 21%? (si/no) ").lower() == "si")
if impuesto :
    impuesto = int(input("¿Cuanto es el impuesto?: "))
    print(f"Nuevo impuesto aplicado: {impuesto}%")
else:
    impuesto = 21

mostrar_recibo_detallado(nombre, precio, cantidad, descuento, impuesto)
print(f"TOTAL A PAGAR: ${calcular_total_con_impuestos(precio, cantidad, descuento, impuesto):.2f}")