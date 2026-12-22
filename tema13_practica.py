inventario = [
    {"nombre" : "Ajo",
    "precio" : 11000,
    "stock" : 50,
    "categoria" : "Especias",
    "proveedor" : "Distribuidora Norte"},
    {"nombre" : "Canela",
        "precio" : 11000,
        "stock" : 20,
        "categoria" : "Especias",
        "proveedor" : "Condimentos la monita"},
    {"nombre" : "Curcuma",
        "precio" : 11900,
        "stock" : 5,
        "categoria" : "Especias",
        "proveedor" : "Distribuidora Norte"},
    {"nombre" : "Color",
        "precio" : 5600,
        "stock" : 36,
        "categoria" : "Aditivos",
        "proveedor" : "Distribuidora Norte"},
    {"nombre" : "Oregano",
        "precio" : 18000,
        "stock" : 16,
        "categoria" : "Finas hierbas",
        "proveedor" : "Condimentos la monita"}
]

opcion = 0

while opcion != 5 :
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Buscar producto")
    print("2. Actualizar stock")
    print("3. Mostrar inventario")
    print("4. Eliminar productos sin stock")
    print("5. Salir")

    opcion = int(input("Elija una opción: "))

    if opcion == 1 :
        print("\n=== BÚSQUEDA DE PRODUCTO ===")
        producto = input("¿Que producto está buscando? ")
        encontrado = False

        for producto_inventario in inventario :
            if producto_inventario.get("nombre") == producto :
                print("\n✓ Producto encontrado")
                print(f"Nombre: {producto_inventario['nombre']}")
                print(f"Precio: ${producto_inventario['precio']:.2f}")
                print(f"Stock: {producto_inventario['stock']}")
                print(f"Categoria: {producto_inventario['categoria']}")
                print(f"Proveedor: {producto_inventario['proveedor']}")
                encontrado = True
                break

        if not encontrado :
            print("\n✗ Producto no encontrado")

    elif opcion == 2 :
        print("\n=== ACTUALIZAR STOCK ===")
        producto = input("¿Que producto desea modificar? ")
        encontrado = False

        while True:
            try:
                stock_nuevo = int(input(f"¿Cuantas unidades hay de {producto}? "))
                if stock_nuevo >= 0 :
                    break
                else:
                    print("Ingrese un numero positivo o 0")
            except ValueError:
                print("⚠ Debe ingresar un número entero")

        for producto_inventario in inventario :
            if producto_inventario.get("nombre") == producto :                
                print(f"Nombre: {producto_inventario['nombre']}")
                print(f"Stock actual: {producto_inventario['stock']}")

                producto_inventario.update({"stock": stock_nuevo})

                print("\n✓ Producto actualizado")
                print(f"Nombre: {producto_inventario['nombre']}")
                print(f"Stock nuevo: {producto_inventario['stock']}")
                encontrado = True
                break
        if not encontrado:
            print("\n✗ Producto no encontrado")

    elif opcion == 3 :
        print("\n=== INVENTARIO ORDENADO POR PRECIO (Mayor a Menor) ===")
        inventario.sort(key=lambda p: p["precio"], reverse=True)        
        for i, producto in enumerate(inventario, start=1) :
            print(f"{i}. {producto['nombre']} - ${producto['precio']:.2f} - Stock: {producto['stock']}")

    elif opcion == 4 :
        print("\n=== ELIMINAR PRODUCTOS SIN STOCK ===")
        inventario_con_stock = []
        productos_eliminados = 0
        for producto_inventario in inventario :
            if producto_inventario.get("stock") == 0 :                
                productos_eliminados += 1
            else:
                inventario_con_stock.append(producto_inventario)

        inventario = inventario_con_stock

        print(f"\nEliminados: {productos_eliminados} productos sin stock")
        print("\n=== INVENTARIO FINAL ===")
        for i, producto in enumerate(inventario_con_stock, start=1) :
            print(f"{i}. {producto['nombre']} - ${producto['precio']:.2f} - Stock: {producto['stock']}")
