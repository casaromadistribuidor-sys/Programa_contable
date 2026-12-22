nombre_producto = input("Ingrese el nombre del producto ")
precio_producto = float(input(f"Ingrese el precio de {nombre_producto} "))
cantidad_producto = int(input(f"¿Cuantas unidades de {nombre_producto} hay? "))

total = precio_producto * cantidad_producto

print("--- SISTEMA DE VENTAS ---")
print(f"Nombre del producto: {nombre_producto}")
print(f"Precio unitario: ${precio_producto:.2f}")
print(f"Cantidad: {cantidad_producto}")

print("--- RESUMEN DE VENTA ---")
print(f"Producto: {nombre_producto}")
print(f"Cantidad: {cantidad_producto}")
print(f"Total a pagar: {total:.2f}")