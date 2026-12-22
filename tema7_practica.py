productos = [
    {"producto" : "ajo", "precio" : 11000.00, "stock" : 5},
    {"producto" : "oregano", "precio" : 18500.00, "stock" : 10},
    {"producto" : "tomillo", "precio" : 18500.00, "stock" : 25},
    {"producto" : "albahaca", "precio" : 21000.00, "stock" : 5},
    {"producto" : "canela", "precio" : 36000.00, "stock" : 2}
]
total_productos = 0
poca_existencia = 0
total = 0

print("--- INVENTARIO ACTUAL ---")
for producto in productos :
    nombre = producto["producto"]
    precio = producto["precio"]    
    cantidad = producto["stock"]
    if cantidad < 10 :
        poca_existencia += 1

    total += precio * cantidad
    total_productos += 1
    print(f"Producto {nombre} | Precio ${precio:.2f} | Cantidad {cantidad}")

print("--- RESUMEN DEL INVENTARIO ---")
print(f"Total de productos: {total_productos}")
print(f"Valor total del inventario: {total:.2f}")
print(f"Productos por reabastecer (stock < 10): {poca_existencia}")
