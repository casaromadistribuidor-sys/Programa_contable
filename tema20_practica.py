def guardar_ventas(ventas):
    with open("ventas.txt", "w") as archivo:
        for i, venta in enumerate(ventas, start=1):
            archivo.write(f"{venta:.2f}\n")

def cargar_ventas():    
    ventas=[]
    try:
        with open("ventas.txt", "r") as archivo:
            for linea in archivo:
                ventas.append(float(linea.strip()))
                #print(linea.strip())
    except FileNotFoundError:
        print("⚠ No se encontró archivo de ventas. Empezando con lista vacía.")

    return ventas

def mostrar_menu():
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Registrar nueva venta")
    print("2. Ver todas las ventas")
    print("3. Guardar ventas en archivo")
    print("4. Salir")

opcion = 0
ventas = cargar_ventas()

while opcion != 4 :
    mostrar_menu()
    opcion = int(input("\nElija una opción: "))

    if opcion == 1:
        while True:
            try:
                precio = float(input(f"Precio: "))
                if precio > 0 :
                    break
                else:
                    print("El precio debe ser mayor a cero")
            except ValueError:
                print("⚠ Debe ingresar un número")
        
        while True:
            try:
                cantidad = int(input(f"Cantidad: "))
                if cantidad > 0 :
                    break
                else:
                    print("Dato no valido")
            except ValueError:
                print("⚠ Debe ingresar un número entero")

        total = precio * cantidad
        ventas.append(total)

    elif opcion == 2 :
        if len(ventas) == 0:
            print("⚠ No hay ventas registradas")
        else:
            for i, venta in enumerate(ventas, start=1):
                print(f"Venta #{i}: ${venta:.2f}")

    elif opcion == 3 :
        guardar_ventas(ventas)
        print("Ventas actualizadas")

    elif opcion == 4 :
        guardar_ventas(ventas)
        print("¡Hasta luego!")
