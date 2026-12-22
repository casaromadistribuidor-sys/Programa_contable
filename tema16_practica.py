def calcular_descuento(subtotal, porcentaje_descuento):
    monto_descuento =  (subtotal * porcentaje_descuento) / 100
    subtotal_con_descuento = subtotal - monto_descuento
    return monto_descuento, subtotal_con_descuento

def calcular_impuesto(base, porcentaje_impuesto):
    monto_impuesto = (base * porcentaje_impuesto) / 100
    total_con_impuesto = base + monto_impuesto
    return monto_impuesto, total_con_impuesto

def generar_recibo_completo(precio, cantidad, descuento=0, impuesto=21):
    subtotal = precio * cantidad
    monto_descuento, subtotal_con_descuento = calcular_descuento(subtotal, descuento)
    monto_impuesto, total_final = calcular_impuesto(subtotal_con_descuento, impuesto)    
    return subtotal, monto_descuento, subtotal_con_descuento, monto_impuesto, total_final

def imprimir_recibo(nombre, precio, cantidad, subtotal, monto_descuento, subtotal_con_descuento, monto_impuesto, porcentaje_descuento, porcentaje_impuesto, total_final):
    print("=== RECIBO DETALLADO ===")
    print(f"Producto: {nombre}")
    print(f"Precio unitario: ${precio:.2f}")
    print(f"Cantidad: {cantidad}")
    print("--------------------------------")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Descuento ({porcentaje_descuento}%): -${monto_descuento:.2f}")
    print(f"Subtotal con descuento: ${subtotal_con_descuento:.2f}")
    print(f"Impuesto ({porcentaje_impuesto}%): ${monto_impuesto:.2f}")
    print("--------------------------------")
    print(f"TOTAL A PAGAR: ${total_final:.2f}")

print("\n=== DATOS DEL PRODUCTO ===")
nombre = input("Nombre del producto: ")
precio = float(input(f"Precio unitario de {nombre}: "))
cantidad = int(input(f"Cantidad de {nombre}: "))
tiene_descuento = input("¿Tiene descuento (si/no)? ").lower() == "si"
porcentaje_descuento = 0
if tiene_descuento :
    porcentaje_descuento = int(input("¿Cuanto es el descuento?: "))
    print(f"Porcentaje de descuento: {porcentaje_descuento}%")
impuesto_diferente = input("¿Impuesto diferente al 21%? (si/no) ").lower() == "si"
porcentaje_impuesto = 21
if impuesto_diferente :
    porcentaje_impuesto = int(input("¿Cuanto es el impuesto?: "))
    print(f"Nuevo impuesto aplicado: {porcentaje_impuesto}%")

subtotal, monto_descuento, subtotal_con_descuento, monto_impuesto, total_final  = generar_recibo_completo(precio, cantidad, porcentaje_descuento, porcentaje_impuesto)

imprimir_recibo(nombre, precio, cantidad, subtotal, monto_descuento, subtotal_con_descuento, monto_impuesto, porcentaje_descuento, porcentaje_impuesto, total_final)