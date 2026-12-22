nombre_producto = input("Ingrese el nombre del producto ")
precio_unitario = float(input(f"Ingrese el precio de {nombre_producto} "))
cantidad_producto = int(input(f"¿Cuantas unidades de {nombre_producto} hay? "))
tipo_cliente = int(input("¿Que tipo de cliente es: 1 = Normal, 2 = VIP, 3 = Mayorista? "))

sub_total = precio_unitario * cantidad_producto
descuento = ""
total = 0

if tipo_cliente == 2:
    total = sub_total - (sub_total * 0.1)
    descuento = "10%"
elif tipo_cliente == 3:
    total = sub_total - (sub_total * 0.2)
    descuento = "20%"
elif tipo_cliente == 1:
    total = sub_total
    descuento = "0%"

print("--- SISTEMA DE VENTAS ---")
print(f"Nombre del producto: {nombre_producto}")
print(f"Precio unitario: ${precio_unitario:.2f}")
print(f"Cantidad: {cantidad_producto}")
print(f"Tipo de cliente: {tipo_cliente}")

print("--- RESUMEN DE VENTA ---")
print(f"Producto: {nombre_producto}")
print(f"Cantidad: {cantidad_producto}")
print(f"Subtotal: {sub_total:.2f}")
print(f"Descuento: {descuento}")
print(f"Total a pagar: {total:.2f}")