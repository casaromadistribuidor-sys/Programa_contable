from pathlib import Path
import json

class ProductoNoEncontradoError(Exception):
    pass

CARPETA_DATOS = Path("datos")
CARPETA_DATOS.mkdir(parents=True, exist_ok=True)

RUTA_INVENTARIO = CARPETA_DATOS / "inventario.json"


def guardar_inventario(inventario):
    with open(RUTA_INVENTARIO, "w") as archivo:
        json.dump(inventario, archivo, indent=4)

def cargar_inventario():
    productos = []
    try:
        with open(RUTA_INVENTARIO, "r") as archivo:
            productos = json.load(archivo)
    except FileNotFoundError:
            print("⚠ No se encontró archivo de inventario. Empezando con inventario vacio.")
    return productos

def encontrar_producto(inventario, nombre):
    encontrado = None
    for p in inventario:
        if p["nombre"] == nombre:
            encontrado = p
            break
    if encontrado is None:
        raise ProductoNoEncontradoError(f"El producto '{nombre}' no está registrado")

    return encontrado

def mostrar_producto_encontrado(producto):      
    print(f"Precio unitario: ${producto['precio']:.2f}")
    print(f"Unidades disponibles: {producto['stock']}")        

def actualizar_stock(inventario, nombre, stock_nuevo):
    encontrado = None
    for p in inventario :
        if p["nombre"] == nombre :            
            encontrado = p
            break
    
    if encontrado is None :
            raise ProductoNoEncontradoError(f"El producto '{nombre}' no existe")

    encontrado["stock"] = stock_nuevo

def mostrar_menu():
    print("\n=== MENÚ PRINCIPAL ===")
    print("1. Agregar producto")
    print("2. Ver inventario completo")
    print("3. Buscar producto por nombre")
    print("4. Actualizar stock de producto")
    print("5. Ver ruta del archivo")
    print("6. Salir")

opcion = 0
productos = cargar_inventario()

while opcion != 6 :
    mostrar_menu()
    opcion = int(input("\nElija una opción: "))

    if opcion == 1:
        nombre_producto = ""
        while nombre_producto == "":
            nombre_producto = input("Nombre del producto: ")
            if nombre_producto == "" :
                print("Ingrese un nombre valido")
        categoria_producto = ""
        while categoria_producto == "":
            categoria_producto = input("Categoria del producto: ")
            if categoria_producto == "" :
                print("Ingrese una categoria valida")
        while True:
            try:
                precio_unitario = float(input(f"Precio unitario de {nombre_producto}: "))
                if precio_unitario > 0 :
                    break
                else:
                    print("El precio debe ser mayor a cero")
            except ValueError:
                print("⚠ Debe ingresar un número")
        
        while True:
            try:
                cantidad_producto = int(input(f"Cantidad de {nombre_producto}: "))
                if cantidad_producto > 0 :
                    break
                else:
                    print("Dato no valido")
            except ValueError:
                print("⚠ Debe ingresar un número entero")

        producto = {
            "nombre": nombre_producto,
            "precio": precio_unitario,
            "stock": cantidad_producto,
            "categoria": categoria_producto
            }

        try:
            encontrar_producto(productos, nombre_producto)
            print(f"⚠ El producto '{nombre_producto}' ya existe")
        except ProductoNoEncontradoError:
            productos.append(producto)
            print("✓ Producto agregado")

    elif opcion == 2:
        if len(productos) == 0:
            print("⚠ No hay productos registrados")
        else:
            for i, producto in enumerate(productos, start=1):                
                print(f"Producto #{i}. {producto['nombre']} - ${producto['precio']:.2f} - Stock: {producto['stock']}")

    elif opcion == 3:
        nombre_producto = ""
        while nombre_producto == "":
            nombre_producto = input("Nombre del producto: ")
            if nombre_producto == "" :
                print("Ingrese un nombre valido")

        try:
            producto_encontrado = encontrar_producto(productos, nombre_producto)
            mostrar_producto_encontrado(producto_encontrado)
        except ProductoNoEncontradoError as e:
             print(f"❌ Error: {e}")

    elif opcion == 4:
        nombre_producto = ""
        while nombre_producto == "":
            nombre_producto = input("Nombre del producto: ")
            if nombre_producto == "" :
                print("Ingrese un nombre valido")

        try:
            producto_encontrado = encontrar_producto(productos, nombre_producto)            
        except ProductoNoEncontradoError as e:
                print(f"❌ Error: {e}")
        else:
            mostrar_producto_encontrado(producto_encontrado)

            while True:
                try:
                    cantidad = int(input(f"Nuevo stock: "))
                    if cantidad > 0 :
                        break
                    else:
                        print("Dato no valido")
                except ValueError:
                    print("⚠ Debe ingresar un número entero")

            actualizar_stock(productos, nombre_producto, cantidad)            
            print(f"✓ Stock actualizado: {nombre_producto} ahora tiene {cantidad} unidades")

    elif opcion == 5:
        print(f"\n📁 Ruta del archivo de datos: {RUTA_INVENTARIO.absolute()}")

    elif opcion == 6:
        guardar_inventario(productos)
        print(f"✓ Inventario guardado en: {RUTA_INVENTARIO.absolute()}")
        print("¡Hasta luego!")