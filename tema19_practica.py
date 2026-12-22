class StockInsuficienteError(Exception):
    pass

class ProductoNoEncontradoError(Exception):
    pass

inventario = [
    {"nombre" : "Ajo","precio" : 11000,"stock" : 50, "categoria" : "Especias", "proveedor" : "Distribuidora Norte"},
    {"nombre" : "Canela", "precio" : 11000,"stock" : 20,"categoria" : "Especias","proveedor" : "Condimentos la monita"},
    {"nombre" : "Curcuma","precio" : 11900,"stock" : 5,"categoria" : "Especias","proveedor" : "Distribuidora Norte"},
    {"nombre" : "Color","precio" : 5600,"stock" : 36,"categoria" : "Aditivos","proveedor" : "Distribuidora Norte"},
    {"nombre" : "Oregano","precio" : 18000,"stock" : 16,"categoria" : "Finas hierbas","proveedor" : "Condimentos la monita"}
]

def vender_producto(inventario, nombre, cantidad):
    encontrado = None
    for p in inventario :
        if p["nombre"] == nombre :            
            encontrado = p
            break

    if encontrado is None :
        raise ProductoNoEncontradoError(f"El producto '{nombre}' no existe")

    if encontrado["stock"] < cantidad:
        raise StockInsuficienteError(
            f"Stock insuficiente de '{nombre}'. "
            f"Disponible {encontrado['stock']}, solicitado: {cantidad}"
        )

    encontrado["stock"] -= cantidad
    return encontrado, cantidad * encontrado["precio"]

def mostrar_producto_encontrado(nombre, precio, stock, categoria, proveedor):
    print("\n✓ Producto encontrado")
    print(f"Nombre: {nombre}")
    print(f"Precio: ${precio:.2f}")
    print(f"Stock: {stock}")
    print(f"Categoria: {categoria}")
    print(f"Proveedor: {proveedor}")

def procesar_venta(inventario, nombre, cantidad):
        try:
            producto, total = vender_producto(inventario, nombre, cantidad)
            mostrar_producto_encontrado(
                producto["nombre"],
                producto["precio"],
                producto["stock"] + cantidad,
                producto["categoria"],
                producto["proveedor"]
            )
        except ProductoNoEncontradoError as e:
            print(f"❌ Error: {e}")
        except StockInsuficienteError as e:
            print(f"❌ Error: {e}")
        else:
            print(f"✅ Venta exitosa: {cantidad} x {nombre} = ${total:.2f}")
        finally:
            print("📋 Operación finalizada\n")

def mostrar_invetario(inventario):
    print("\n=== INVENTARIO INICIAL ===")
    for i, producto in enumerate(inventario, start=1) :
        print(f"{i}. {producto['nombre']} - ${producto['precio']:.2f} - Stock: {producto['stock']}")
    print("\n")



mostrar_invetario(inventario)
producto = input("¿Que producto está buscando? ")
cantidad = int(input(f"Cuantas unidades de {producto} requiere? "))

procesar_venta(inventario, producto, cantidad)

