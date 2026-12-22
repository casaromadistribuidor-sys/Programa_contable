from utilidades.archivos import cargar_productos, guardar_productos
from constantes import RUTA_PRODUCTOS


class ProductoNoEncontradoError(Exception):
    """Excepción cuando el producto no existe en el inventario"""
    pass


class ProductoDuplicadoError(Exception):
    """Excepción cuando se intenta agregar un producto que ya existe"""
    pass


def cargar_inventario():
    """Carga el inventario desde el archivo JSON"""
    return cargar_productos(RUTA_PRODUCTOS)


def guardar_inventario(productos):
    """Guarda el inventario en el archivo JSON"""
    guardar_productos(productos, RUTA_PRODUCTOS)


def agregar_producto(productos, nombre, precio, stock, categoria, proveedor):
    """Agrega un nuevo producto al inventario.
    
    Raises:
        ProductoDuplicadoError: Si el producto ya existe
    """
    # Validar que no exista
    for p in productos:
        if p["nombre"].lower() == nombre.lower():
            raise ProductoDuplicadoError(f"El producto '{nombre}' ya existe en el inventario")
    
    # Crear nuevo producto
    nuevo_producto = {
        "nombre": nombre,
        "precio": precio,
        "stock": stock,
        "categoria": categoria,
        "proveedor": proveedor
    }
    
    productos.append(nuevo_producto)
    guardar_inventario(productos)
    return nuevo_producto


def buscar_producto(productos, nombre):
    """Busca un producto por nombre.
    
    Returns:
        El producto encontrado (diccionario)
    
    Raises:
        ProductoNoEncontradoError: Si el producto no existe
    """
    for p in productos:
        if p["nombre"].lower() == nombre.lower():
            return p
    
    raise ProductoNoEncontradoError(f"El producto '{nombre}' no existe en el inventario")


def listar_productos(productos):
    """Retorna una lista formateada de todos los productos"""
    if not productos:
        return []
    
    lista_formateada = []
    for i, p in enumerate(productos, start=1):
        lista_formateada.append(
            f"{i}. {p['nombre']} - ${p['precio']:.2f} - Stock: {p['stock']} - {p['categoria']}"
        )
    return lista_formateada


def actualizar_stock(productos, nombre, nuevo_stock):
    """Actualiza el stock de un producto.
    
    Raises:
        ProductoNoEncontradoError: Si el producto no existe
    """
    producto = buscar_producto(productos, nombre)  # Lanza excepción si no existe
    producto["stock"] = nuevo_stock
    guardar_inventario(productos)
    return producto


def eliminar_producto(productos, nombre):
    """Elimina un producto del inventario.
    
    Raises:
        ProductoNoEncontradoError: Si el producto no existe
    """
    for i, p in enumerate(productos):
        if p["nombre"].lower() == nombre.lower():
            producto_eliminado = productos.pop(i)
            guardar_inventario(productos)
            return producto_eliminado
    
    raise ProductoNoEncontradoError(f"El producto '{nombre}' no existe en el inventario")