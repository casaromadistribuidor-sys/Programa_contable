productos = [
    {"producto" : "ajo", "precio" : 11000.00, "stock" : 5},
    {"producto" : "oregano", "precio" : 18500.00, "stock" : 10},
    {"producto" : "tomillo", "precio" : 18500.00, "stock" : 0},
    {"producto" : "albahaca", "precio" : 21000.00, "stock" : 5},
    {"producto" : "canela", "precio" : 36000.00, "stock" : 2}
]
buscar_producto = input("Ingrese el nombre del producto que está buscando ")

print("=== BÚSQUEDA DE PRODUCTO ===")
for producto in productos :
    nombre = producto["producto"]
    if nombre == buscar_producto :
        print("✓ Producto encontrado")
        break
        print("Buscando...")
else :
    print("✗ Producto no encontrado")

print("=== PRODUCTOS DISPONIBLES ===")
for producto in productos :
    nombre = producto["producto"]
    cantidad = producto["stock"]
    if cantidad == 0 :
        print(f"⚠ {nombre} sin stock - omitido")
        continue
    elif cantidad > 0 :
        print(f"✓ {nombre} disponible: {cantidad} unidades")