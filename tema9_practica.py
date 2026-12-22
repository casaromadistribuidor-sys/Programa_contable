opcion = 0

while opcion != 2 :
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Registrar nueva venta")
    print("2. Salir")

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

        print("=== PRODUCTO INGRESADO ===")
        print(f"Nombre del producto: {nombre_producto}")
        print(f"Precio unitario: ${precio_unitario:.2f}")
        print(f"Cantidad: {cantidad_producto}")
        print(f"Total: {cantidad_producto * precio_unitario:.2f}")

    elif opcion == 2 :
        print("Salir")