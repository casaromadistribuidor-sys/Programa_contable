from utilidades.archivos import cargar_ventas, guardar_ventas
from constantes import RUTA_VENTAS, IVA_TASA
from servicios.inventario import buscar_producto, ProductoNoEncontradoError

class StockInsuficienteError(Exception):
    """Excepción cuando no hay suficiente stock para la venta"""
    pass


def cargar_historial_ventas():
    """Carga el historial de ventas desde el archivo JSON"""
    return cargar_ventas(RUTA_VENTAS)


def guardar_historial_ventas(ventas):
    """Guarda el historial de ventas en el archivo JSON"""
    guardar_ventas(ventas, RUTA_VENTAS)


def registrar_venta_en_historial(ventas, venta_dict):
    """Registra una venta en el historial.
    
    Args:
        ventas: Lista de ventas (se modifica in-place)
        venta_dict: Diccionario con los datos de la venta
    
    Returns:
        El número de venta asignado
    """
    numero_venta = len(ventas) + 1
    venta_dict["numero"] = numero_venta
    ventas.append(venta_dict)
    guardar_historial_ventas(ventas)
    return numero_venta

def calcular_subtotal(precio, cantidad):
    """Calcula el subtotal (precio × cantidad)"""
    return precio * cantidad


def calcular_descuento(subtotal, porcentaje):
    """Calcula el descuento.
    
    Args:
        subtotal: Monto sobre el cual aplicar el descuento
        porcentaje: Porcentaje de descuento (0-100)
    
    Returns:
        Tupla (monto_descuento, subtotal_con_descuento)
    """
    monto_descuento = (subtotal * porcentaje) / 100
    subtotal_con_descuento = subtotal - monto_descuento
    return monto_descuento, subtotal_con_descuento


def calcular_iva(base, tasa=IVA_TASA):
    """Calcula el IVA.
    
    Args:
        base: Monto sobre el cual aplicar el IVA
        tasa: Tasa de IVA (por defecto usa IVA_TASA de constantes)
    
    Returns:
        Tupla (monto_iva, total_con_iva)
    """
    monto_iva = base * tasa
    total_con_iva = base + monto_iva
    return monto_iva, total_con_iva


def procesar_venta(inventario, ventas, nombre_producto, cantidad, descuento_porcentaje=0):
    """Procesa una venta completa.
    
    Args:
        inventario: Lista de productos
        ventas: Lista de ventas (historial)
        nombre_producto: Nombre del producto a vender
        cantidad: Cantidad a vender
        descuento_porcentaje: Porcentaje de descuento (0 por defecto)
    
    Returns:
        Diccionario con todos los datos de la venta
    
    Raises:
        ProductoNoEncontradoError: Si el producto no existe
        StockInsuficienteError: Si no hay stock suficiente
    """
    # 1. Buscar producto (lanza excepción si no existe)
    producto = buscar_producto(inventario, nombre_producto)
    
    # 2. Validar stock
    if producto["stock"] < cantidad:
        raise StockInsuficienteError(
            f"Stock insuficiente de '{nombre_producto}'. "
            f"Disponible: {producto['stock']}, Solicitado: {cantidad}"
        )
    
    # 3. Calcular totales
    subtotal = calcular_subtotal(producto["precio"], cantidad)
    monto_descuento, subtotal_con_descuento = calcular_descuento(subtotal, descuento_porcentaje)
    monto_iva, total = calcular_iva(subtotal_con_descuento)
    
    # 4. Descontar stock del inventario
    producto["stock"] -= cantidad
    
    # 5. Crear diccionario de la venta
    venta_dict = {
        "producto": producto["nombre"],
        "precio_unitario": producto["precio"],
        "cantidad": cantidad,
        "subtotal": subtotal,
        "descuento_porcentaje": descuento_porcentaje,
        "monto_descuento": monto_descuento,
        "subtotal_con_descuento": subtotal_con_descuento,
        "iva": monto_iva,
        "total": total
    }
    
    # 6. Registrar en historial (asigna número automáticamente)
    numero_venta = registrar_venta_en_historial(ventas, venta_dict)
    venta_dict["numero"] = numero_venta
    
    return venta_dict

def obtener_estadisticas_generales(ventas):
    """Calcula estadísticas generales de las ventas.
    
    Returns:
        Diccionario con las estadísticas
    """
    if not ventas:
        return None
    
    montos = [v['total'] for v in ventas]
    
    return {
        "total_ventas": len(ventas),
        "monto_total": sum(montos),
        "venta_mas_alta": max(montos),
        "venta_mas_baja": min(montos),
        "promedio": sum(montos) / len(ventas)
    }


def obtener_productos_mas_vendidos(ventas, top_n=5):
    """Retorna los productos más vendidos por cantidad.
    
    Returns:
        Lista de tuplas (nombre_producto, cantidad_total_vendida)
    """
    productos_vendidos = {}
    
    for venta in ventas:
        nombre = venta['producto']
        cantidad = venta['cantidad']
        productos_vendidos[nombre] = productos_vendidos.get(nombre, 0) + cantidad
    
    # Ordenar por cantidad descendente
    productos_ordenados = sorted(
        productos_vendidos.items(),
        key=lambda x: x[1],
        reverse=True
    )
    
    return productos_ordenados[:top_n]


def obtener_ventas_por_categoria(ventas, inventario):
    """Calcula el monto total vendido por categoría.
    
    Returns:
        Diccionario {categoria: monto_total}
    """
    ventas_por_categoria = {}
    
    # Crear mapa producto -> categoría
    producto_categoria = {p['nombre']: p['categoria'] for p in inventario}
    
    for venta in ventas:
        categoria = producto_categoria.get(venta['producto'], "Sin categoría")
        ventas_por_categoria[categoria] = ventas_por_categoria.get(categoria, 0) + venta['total']
    
    return ventas_por_categoria


def obtener_productos_sin_stock(inventario):
    """Retorna la lista de productos con stock 0."""
    return [p for p in inventario if p['stock'] == 0]