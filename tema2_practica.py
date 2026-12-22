precio = 850000.00
cantidad = 3
porcentaje_descuento = 10

subtotal = precio * cantidad
descuento = (subtotal * porcentaje_descuento) / 100
subtotal_con_descuento = subtotal - descuento
iva = subtotal_con_descuento * 0.21
total_final = subtotal_con_descuento + iva

print(f"Subtotal: {subtotal}")
print(f"Descuento (10%): {descuento}")
print(f"Subtotal con descuento: {subtotal_con_descuento:.2f}")
print(f"IVA (21%): {iva}")
print(f"Total final: {total_final}")