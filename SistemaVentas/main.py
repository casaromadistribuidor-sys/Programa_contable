from pathlib import Path
import sys

# Agregar ruta actual al path para importar módulos
sys.path.append(str(Path(__file__).parent))

from constantes import NOMBRE_EMPRESA, VERSION

def mostrar_banner():
    print("╔" + "═" * 40 + "╗")
    print(f"║   {NOMBRE_EMPRESA:^38}║")
    print(f"║{'Sistema de Gestión v' + VERSION:^40}║")
    print("╚" + "═" * 40 + "╝")

def main():
    mostrar_banner()
    
    while True:
        print("\n=== MENÚ PRINCIPAL ===")
        print("1. Gestión de Inventario")
        print("2. Registrar Venta")
        print("3. Reportes y Estadísticas")  # ← NUEVA OPCIÓN
        print("4. Salir")
        
        opcion = input("\nElija una opción: ")
        
        if opcion == "1":
            menu_inventario()
        elif opcion == "2":
            menu_ventas()
        elif opcion == "3":  # ← NUEVA OPCIÓN
            menu_reportes()
        elif opcion == "4":
            print("\n¡Hasta luego!")
            break
        else:
            print("\n⚠ Opción no válida")

def menu_inventario():
    """Submenú de gestión de inventario"""
    from servicios.inventario import (
        cargar_inventario, agregar_producto, buscar_producto,
        listar_productos, actualizar_stock, eliminar_producto,
        ProductoNoEncontradoError, ProductoDuplicadoError
    )
    from utilidades.validaciones import validar_numero_positivo, validar_entero_positivo, validar_texto
    
    productos = cargar_inventario()
    
    while True:
        print("\n=== GESTIÓN DE INVENTARIO ===")
        print("1. Agregar producto")
        print("2. Ver inventario completo")
        print("3. Buscar producto")
        print("4. Actualizar stock")
        print("5. Eliminar producto")
        print("6. Volver al menú principal")
        
        opcion = input("\nElija una opción: ")
        
        if opcion == "1":
            print("\n--- AGREGAR PRODUCTO ---")
            nombre = validar_texto("Nombre del producto")
            categoria = validar_texto("Categoría")
            proveedor = validar_texto("Proveedor")
            precio = validar_numero_positivo("Precio unitario")
            stock = validar_entero_positivo("Stock inicial")
            
            try:
                producto = agregar_producto(productos, nombre, precio, stock, categoria, proveedor)
                print(f"\n✓ Producto agregado exitosamente:")
                print(f"  {producto['nombre']} - ${producto['precio']:.2f} - Stock: {producto['stock']}")
            except ProductoDuplicadoError as e:
                print(f"\n⚠ {e}")
        
        elif opcion == "2":
            print("\n--- INVENTARIO COMPLETO ---")
            lista = listar_productos(productos)
            if not lista:
                print("⚠ El inventario está vacío")
            else:
                for linea in lista:
                    print(f"  {linea}")
        
        elif opcion == "3":
            print("\n--- BUSCAR PRODUCTO ---")
            nombre = validar_texto("Nombre del producto a buscar")
            try:
                producto = buscar_producto(productos, nombre)
                print(f"\n✓ Producto encontrado:")
                print(f"  Nombre: {producto['nombre']}")
                print(f"  Precio: ${producto['precio']:.2f}")
                print(f"  Stock: {producto['stock']}")
                print(f"  Categoría: {producto['categoria']}")
                print(f"  Proveedor: {producto['proveedor']}")
            except ProductoNoEncontradoError as e:
                print(f"\n❌ {e}")
        
        elif opcion == "4":
            print("\n--- ACTUALIZAR STOCK ---")
            nombre = validar_texto("Nombre del producto")
            try:
                producto = buscar_producto(productos, nombre)
                print(f"  Stock actual de {producto['nombre']}: {producto['stock']}")
                nuevo_stock = validar_entero_positivo("Nuevo stock")
                actualizar_stock(productos, nombre, nuevo_stock)
                print(f"\n✓ Stock actualizado: {nombre} ahora tiene {nuevo_stock} unidades")
            except ProductoNoEncontradoError as e:
                print(f"\n❌ {e}")
        
        elif opcion == "5":
            print("\n--- ELIMINAR PRODUCTO ---")
            nombre = validar_texto("Nombre del producto a eliminar")
            try:
                confirmar = input(f"¿Está seguro de eliminar '{nombre}'? (si/no): ").lower()
                if confirmar == "si":
                    eliminar_producto(productos, nombre)
                    print(f"\n✓ {nombre} eliminado del inventario")
                else:
                    print("Operación cancelada")
            except ProductoNoEncontradoError as e:
                print(f"\n❌ {e}")
        
        elif opcion == "6":
            print("\nVolviendo al menú principal...")
            break
        
        else:
            print("\n⚠ Opción no válida")

def menu_ventas():
    """Submenú de registro de ventas"""
    from servicios.inventario import cargar_inventario, guardar_inventario, listar_productos
    from servicios.ventas import (
        cargar_historial_ventas, procesar_venta,
        StockInsuficienteError, ProductoNoEncontradoError
    )
    from utilidades.validaciones import validar_texto, validar_entero_positivo
    from constantes import DESCUENTO_MAXIMO
    
    inventario = cargar_inventario()
    ventas = cargar_historial_ventas()
    
    while True:
        print("\n=== REGISTRAR VENTA ===")
        print("1. Nueva venta")
        print("2. Ver historial de ventas")
        print("3. Volver al menú principal")
        
        opcion = input("\nElija una opción: ")
        
        if opcion == "1":
            print("\n--- NUEVA VENTA ---")
            
            # Mostrar inventario disponible
            print("\n📦 Productos disponibles:")
            lista = listar_productos(inventario)
            if not lista:
                print("⚠ No hay productos en el inventario")
                continue
            
            for linea in lista:
                print(f"  {linea}")
            
            # Solicitar datos de la venta
            nombre_producto = validar_texto("\nNombre del producto")
            
            # Buscar producto para mostrar stock disponible
            try:
                from servicios.inventario import buscar_producto
                producto = buscar_producto(inventario, nombre_producto)
                print(f"  Stock disponible: {producto['stock']}")
                
                cantidad = validar_entero_positivo("Cantidad")
                
                # Validar que no exceda el stock
                if cantidad > producto['stock']:
                    print(f"\n⚠ Stock insuficiente. Solo hay {producto['stock']} unidades disponibles")
                    continue
                
                # Preguntar por descuento
                aplicar_descuento = input("¿Aplicar descuento? (si/no): ").lower().strip()
                descuento = 0
                
                if aplicar_descuento == "si":
                    while True:
                        try:
                            descuento = float(input(f"Porcentaje de descuento (máximo {DESCUENTO_MAXIMO*100:.0f}%): "))
                            if 0 <= descuento <= DESCUENTO_MAXIMO * 100:
                                break
                            print(f"⚠ El descuento debe estar entre 0 y {DESCUENTO_MAXIMO*100:.0f}%")
                        except ValueError:
                            print("⚠ Debe ingresar un número válido")
                
                # Procesar venta
                venta = procesar_venta(inventario, ventas, nombre_producto, cantidad, descuento)
                
                # Mostrar recibo
                print("\n" + "═" * 50)
                print(f"  RECIBO DE VENTA #{venta['numero']}")
                print("═" * 50)
                print(f"  Producto: {venta['producto']}")
                print(f"  Precio unitario: ${venta['precio_unitario']:.2f}")
                print(f"  Cantidad: {venta['cantidad']}")
                print(f"  ─────────────────────────────────")
                print(f"  Subtotal: ${venta['subtotal']:.2f}")
                if venta['descuento_porcentaje'] > 0:
                    print(f"  Descuento ({venta['descuento_porcentaje']:.0f}%): -${venta['monto_descuento']:.2f}")
                    print(f"  Subtotal con descuento: ${venta['subtotal_con_descuento']:.2f}")
                print(f"  IVA (21%): ${venta['iva']:.2f}")
                print(f"  ─────────────────────────────────")
                print(f"  TOTAL A PAGAR: ${venta['total']:.2f}")
                print("═" * 50)
                print(f"\n✓ Venta registrada exitosamente")
                print(f"✓ Stock actualizado: {venta['producto']} ahora tiene {producto['stock']} unidades")
                
                # Guardar inventario actualizado
                guardar_inventario(inventario)
                
            except ProductoNoEncontradoError as e:
                print(f"\n❌ {e}")
        
        elif opcion == "2":
            print("\n--- HISTORIAL DE VENTAS ---")
            if not ventas:
                print("⚠ No hay ventas registradas")
            else:
                print(f"\n📜 Total de ventas: {len(ventas)}")
                print("─" * 50)
                for v in ventas:
                    print(f"Venta #{v['numero']}: {v['producto']}")
                    print(f"  Cantidad: {v['cantidad']} × ${v['precio_unitario']:.2f}")
                    print(f"  Total: ${v['total']:.2f}")
                    print("─" * 50)
        
        elif opcion == "3":
            print("\nVolviendo al menú principal...")
            break
        
        else:
            print("\n⚠ Opción no válida")            

def menu_reportes():
    """Submenú de reportes y estadísticas"""
    from servicios.inventario import cargar_inventario
    from servicios.ventas import (
        cargar_historial_ventas,
        obtener_estadisticas_generales,
        obtener_productos_mas_vendidos,
        obtener_ventas_por_categoria,
        obtener_productos_sin_stock
    )
    
    while True:
        print("\n=== REPORTES Y ESTADÍSTICAS ===")
        print("1. Estadísticas generales")
        print("2. Productos más vendidos")
        print("3. Ventas por categoría")
        print("4. Productos sin stock")
        print("5. Volver al menú principal")
        
        opcion = input("\nElija una opción: ")
        
        if opcion == "1":
            inventario = cargar_inventario()
            ventas = cargar_historial_ventas()
            stats = obtener_estadisticas_generales(ventas)
            
            if stats is None:
                print("\n⚠ No hay ventas registradas")
            else:
                print("\n📊 ESTADÍSTICAS GENERALES")
                print("═" * 50)
                print(f"  Total de ventas: {stats['total_ventas']}")
                print(f"  Monto total vendido: ${stats['monto_total']:.2f}")
                print(f"  Venta más alta: ${stats['venta_mas_alta']:.2f}")
                print(f"  Venta más baja: ${stats['venta_mas_baja']:.2f}")
                print(f"  Promedio por venta: ${stats['promedio']:.2f}")
                print("═" * 50)
        
        elif opcion == "2":
            ventas = cargar_historial_ventas()
            if not ventas:
                print("\n⚠ No hay ventas registradas")
            else:
                top_productos = obtener_productos_mas_vendidos(ventas, top_n=5)
                print("\n🏆 PRODUCTOS MÁS VENDIDOS")
                print("═" * 50)
                for i, (producto, cantidad) in enumerate(top_productos, start=1):
                    print(f"  {i}. {producto}: {cantidad} unidades vendidas")
                print("═" * 50)
        
        elif opcion == "3":
            inventario = cargar_inventario()
            ventas = cargar_historial_ventas()
            if not ventas:
                print("\n⚠ No hay ventas registradas")
            else:
                ventas_categoria = obtener_ventas_por_categoria(ventas, inventario)
                monto_total = sum(ventas_categoria.values())
                
                print("\n📂 VENTAS POR CATEGORÍA")
                print("═" * 50)
                for categoria, monto in sorted(ventas_categoria.items(), key=lambda x: x[1], reverse=True):
                    porcentaje = (monto / monto_total) * 100
                    print(f"  {categoria}: ${monto:.2f} ({porcentaje:.1f}%)")
                print("═" * 50)
        
        elif opcion == "4":
            inventario = cargar_inventario()
            sin_stock = obtener_productos_sin_stock(inventario)
            
            if not sin_stock:
                print("\n✓ Todos los productos tienen stock disponible")
            else:
                print("\n⚠️ PRODUCTOS SIN STOCK")
                print("═" * 50)
                for p in sin_stock:
                    print(f"  • {p['nombre']}")
                print("═" * 50)
        
        elif opcion == "5":
            print("\nVolviendo al menú principal...")
            break
        
        else:
            print("\n⚠ Opción no válida")

if __name__ == "__main__":
    main()