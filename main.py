from constantes import IVA_TASA
from funciones_ventas import registrar_venta, mostrar_menu, mostrar_ventas, mostrar_estadisticas, validar_nombre, validar_numero_positivo, validar_entero_positivo

ventas = []
opcion = 0

while opcion != 4 :
    
    mostrar_menu()

    opcion = int(input("Elija una opción: "))

    if opcion == 1 :
        nombre_producto = validar_nombre()

        precio_unitario = validar_numero_positivo(nombre_producto)

        cantidad_producto = validar_entero_positivo(nombre_producto)

        subtotal, total_venta = registrar_venta(ventas, nombre_producto, precio_unitario, cantidad_producto, IVA_TASA)

        
        
    elif opcion == 2 :
       mostrar_ventas(ventas)

    elif opcion == 3 :
        mostrar_estadisticas(ventas)

    elif opcion == 4 :
        print("¡Hasta luego!")