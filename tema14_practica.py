def calcular_total_venta(precio, cantidad):
    total = precio * cantidad
    return total

def mostrar_recibo(nombre, precio, cantidad, total):
    print("\n=== RECIBO DE VENTA ===")
    print(f"Producto: {nombre}")
    print(f"Precio: ${precio:.2f}")
    print(f"Cantidad: {cantidad}")
    print(f"Total: ${total:.2f}")

def validar_numero_positivo(mensaje):
    while True:
        try:
            numero = float(input(mensaje))
            if numero > 0:
                return numero
            else:
                print("⚠ Debe ser mayor a cero")
        except ValueError:
            print("⚠ Debe ingresar un número")

def validar_entero_positivo(mensaje):
    while True:
        try:
            numero = int(input(mensaje))
            if numero > 0:
                return numero
            else:
                print("⚠ Debe ser mayor a cero")
        except ValueError:
            print("⚠ Debe ingresar un número entero")

print("--- REGISTRAR VENTA ---")
producto = input("ingrese el nombre de un producto: ")
precio = validar_numero_positivo(f"Ingrese el valor de {producto}: ")
cantidad = validar_entero_positivo(f"¿Cuantas unidades de {producto}?: ")
total_venta = calcular_total_venta(precio, cantidad)
mostrar_recibo(producto, precio, cantidad, total_venta)