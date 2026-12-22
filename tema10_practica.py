ventas = []
opcion = 0

while opcion != 4 :
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Registrar nueva venta")
    print("2. Ver todas las ventas")
    print("3. Ver estadísticas")
    print("4. Salir")


    opcion = int(input("Elija una opción: "))

    if opcion == 1 :
        nombre_producto = ""
        while nombre_producto == "":
            nombre_producto = input("Ingrese el nombre del producto ")
            if nombre_producto == "" :
                print("Ingrese un nombre valido")
        while True:
            try:
                precio_unitario = float(input(f"Ingrese el precio de {nombre_producto} "))
                if precio_unitario > 0 :
                    break
                else:
                    print("El precio debe ser mayor a cero")
            except ValueError:
                print("⚠ Debe ingresar un número")

        while True:
            try:
                cantidad_producto = int(input(f"¿Cuantas unidades de {nombre_producto} hay? "))
                if cantidad_producto > 0 :
                    break
                else:
                    print("Dato no valido")
            except ValueError:
                print("⚠ Debe ingresar un número entero")

        total_venta = cantidad_producto * precio_unitario

        print("=== PRODUCTO INGRESADO ===")
        print(f"Nombre del producto: {nombre_producto}")
        print(f"Precio unitario: ${precio_unitario:.2f}")
        print(f"Cantidad: {cantidad_producto}")
        print(f"Total: {total_venta:.2f}")

        ventas.append(total_venta)

    elif opcion == 2 :
        if len(ventas) == 0 :
            print("⚠ No hay ventas registradas aún")
        else:
            for i, venta in enumerate(ventas):
                print(f"Venta #{i+1}: ${venta:.2f}")

    elif opcion == 3 :
        cantidad_ventas = len(ventas)
        monto_total = sum(ventas)
        venta_mas_alta = max(ventas)
        venta_mas_baja = min(ventas)
        promedio = monto_total / cantidad_ventas
        print(f"Total ventas realizadas {cantidad_ventas}")
        print(f"Monto total {monto_total:.2f}")
        print(f"Venta más alta {venta_mas_alta:.2f}")
        print(f"Venta más baja {venta_mas_baja:.2f}")
        print(f"Promedio de ventas {promedio:.2f}")

    elif opcion == 4 :
        print("Salir")