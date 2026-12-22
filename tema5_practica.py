nombre_producto = input("Ingrese el nombre del producto ")
precio_unitario = float(input(f"Ingrese el precio de {nombre_producto} "))
cantidad_producto = int(input(f"¿Cuantas unidades de {nombre_producto} hay? "))
cliente_vip = input("¿Es cliente VIP? (Si / No) ").lower() == "si"
cupon_de_descuento = input("¿Tiene cupón de descuento? (Si / No) ").lower() == "si"
dia_de_promocion = input("¿Es día de promoción? (Si / No) ").lower() == "si"

subtotal = precio_unitario * cantidad_producto
descuento = 0

# Promoción 1: Si es VIP AND compró más de 3 unidades → 10% descuento
if cliente_vip and cantidad_producto > 3:
    descuento += 10
    promocion_1 = "✓ Promoción VIP + Cantidad: 10%"
else:
    promocion_1 = "x No aplica la promoción #1"

# Promoción 2: Si tiene cupón OR es día de promoción → 5% descuento adicional
if cupon_de_descuento or dia_de_promocion:
    descuento += 5
    promocion_2 = "✓ Cupon de descuento o día de promoción: 5%"
else:
    promocion_2 = "x No aplica la promoción #2"

# Promoción 3: Si NO es VIP AND compró más de 10 unidades → 15% descuento (promoción mayorista)
if not cliente_vip and cantidad_producto > 10 :
    descuento += 15
    promocion_3 = "✓ No es cliente VIP + cantidad mayor 10: 15%"
else:
    promocion_3 = "x No aplica la promoción #3"

total = subtotal - ((subtotal * descuento) / 100)

print("--- ANALISIS DE PROMOCIONES ---")
print(promocion_1)
print(promocion_2)
print(promocion_3)

print(f"¿Cliente VIP?: {cliente_vip}")

print("--- RESUMEN DE VENTA ---")
print(f"Subtotal: {subtotal:.2f}")
print(f"Descuento: {descuento}")
print(f"Total a pagar: {total:.2f}")