producto = {
    "nombre" : "Ajo",
    "precio" : 11000,
    "stock" : 50,
    "categoria" : "Especias",
    "proveedor" : "Distribuidora Norte"
}
while True:
    try:
        cantidad = int(input("¿Cuantas unidades va a comprar? "))
        if cantidad > 1 and cantidad <= producto["stock"]:
            producto["stock"] -= cantidad
            break                        
        else:
            print(f"El pedido minimo es de 1 y maximo de {producto['stock']}")
    except ValueError:
        print("⚠ Debe ingresar un número")


print("=== INFORMACIÓN DEL PRODUCTO ===")
print(f"Nombre: {producto['nombre']}")
print(f"Categoria: {producto['categoria']}")
print(f"Precio: {producto['precio']}")
print(f"Stock disponible: {producto['stock']}")
print(f"Proveedor: {producto['proveedor']}")

print("=== REGISTRAR VENTA ===")
print(f"Cantidad a comprar: {cantidad}")

print("--- RECIBO DE VENTA ---")
print(f"Producto: {producto['nombre']}")
print(f"Cantidad: {cantidad}")
print(f"Precio unitario: ${producto['precio']:.2f}")
print(f"Total: ${producto['precio'] * cantidad:.2f}")

print("=== STOCK ACTUALIZADO ===")
print(f"Stock restante: {producto['stock']} unidades")