def registrar_venta(ventas, nombre, precio, cantidad, IVA):
    subtotal = precio * cantidad
    total_venta = subtotal + (subtotal * IVA)
    print("\n--- REGISTRAR VENTA ---")
    print(f"Nombre del producto: {nombre}")
    print(f"Precio unitario: ${precio:.2f}")
    print(f"Cantidad: {cantidad}")
    ventas.append(total_venta)
    print(f"✓ Venta registrada: ${subtotal:.2f} (Con IVA: ${total_venta:.2f})")
    return subtotal, total_venta

def mostrar_ventas(ventas):
    print("\n--- VENTAS REGISTRADAS ---")
    if len(ventas) == 0 :
        print("⚠ No hay ventas registradas aún")
    else:
        for i, venta in enumerate(ventas):
            print(f"Venta #{i+1}: ${venta:.2f}")

def mostrar_estadisticas(ventas):
    print("\n--- ESTADÍSTICAS ---")
    if len(ventas) == 0:
        print("⚠ No hay ventas registradas aún")
        return
    cantidad_ventas = len(ventas)
    monto_total = sum(ventas)
    venta_mas_alta = max(ventas)
    venta_mas_baja = min(ventas)
    promedio = monto_total / cantidad_ventas
    print(f"Total ventas realizadas: {cantidad_ventas}")
    print(f"Monto total: ${monto_total:.2f}")
    print(f"Venta más alta: ${venta_mas_alta:.2f}")
    print(f"Venta más baja: ${venta_mas_baja:.2f}")
    print(f"Promedio de ventas: ${promedio:.2f}")

def mostrar_menu():
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Registrar nueva venta")
    print("2. Ver todas las ventas")
    print("3. Ver estadísticas")
    print("4. Salir")

def validar_nombre():
    nombre_producto = ""
    while nombre_producto == "":
        nombre_producto = input("Nombre del producto: ")
        if nombre_producto == "" :
            print("Ingrese un nombre valido")
    return nombre_producto

def validar_numero_positivo(nombre):
    while True:
        try:
            precio_unitario = float(input(f"Precio unitario de {nombre}: "))
            if precio_unitario > 0 :
                break
            else:
                print("El precio debe ser mayor a cero")
        except ValueError:
            print("⚠ Debe ingresar un número")
    return precio_unitario

def validar_entero_positivo(nombre):
    while True:
        try:
            cantidad_producto = int(input(f"Cantidad de {nombre}: "))
            if cantidad_producto > 0 :
                break
            else:
                print("Dato no valido")
        except ValueError:
            print("⚠ Debe ingresar un número entero")
    return cantidad_producto