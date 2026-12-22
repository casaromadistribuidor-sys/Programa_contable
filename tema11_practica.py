CONFIGuracion_SISTEMA = ("Mi Tienda de Especias", 0.21, 0.30)
CATEGORIAS = [
    ("Especias", "ESP"),
    ("Hierbas", "HIE"),
    ("Semillas", "SEM")
]

nombre_empresa, tasa_IVA, max_descuento =CONFIGuracion_SISTEMA

venta_actual = ("Tomillo", 18500, 2)
nombre, precio, cantidad = venta_actual
subtotal = precio * cantidad
iva_aplicado = subtotal * tasa_IVA
total = subtotal + iva_aplicado

print("=== CONFIGURACIÓN DEL SISTEMA ===")
print(f"Nombre de la empresa: {nombre_empresa}")
print(f"Tasa de IVA: {tasa_IVA * 100}%")
print(f"Descuento máximo permitido: {max_descuento * 100}%")

print("=== CATEGORÍAS DISPONIBLES ===")
for i in CATEGORIAS :
    categoria, codigo = i
    print(f"Categoria: {categoria}, Codigo: {codigo}")

print("=== RECIBO DE VENTA ===")
print(f"Producto: {nombre}, Precio: ${precio:.2f}, Cantidad: {cantidad}")
print(f"Cantidad: {cantidad}")
print(f"Precio: ${precio:.2f}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"IVA (21%): ${iva_aplicado:.2f}")
print(f"Total: {total:.2f}")