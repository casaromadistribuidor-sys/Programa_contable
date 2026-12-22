opcion = 0
total_ventas_del_dia = 0

while opcion != 3:
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Registrar nueva venta")
    print("2. Ver total de ventas del día")
    print("3. Salir")
    
    opcion = int(input("Elija una opción: "))

    if opcion == 1:
        nombre_producto = input("Ingrese el nombre del producto ")
        precio_unitario = float(input(f"Ingrese el precio de {nombre_producto} "))
        cantidad_producto = int(input(f"¿Cuantas unidades de {nombre_producto} hay? "))

        total = precio_unitario * cantidad_producto
        total_ventas_del_dia += total

        print(f"Total a pagar: {total:.2f}")

    elif opcion == 2:
        print(f"Total ventas del día: {total_ventas_del_dia:.2f}")

    elif opcion == 3:
        print("Programa terminado")

    else:
        print("Opción no valida")