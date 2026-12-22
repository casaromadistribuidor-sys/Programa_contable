import json
from pathlib import Path

def cargar_productos(ruta_archivo):
    """Carga la lista de productos desde un archivo JSON.
    
    Args:
        ruta_archivo: Path al archivo JSON
    
    Returns:
        Lista de diccionarios con los productos. Lista vacía si el archivo no existe.
    """
    try:
        with open(ruta_archivo, "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        print("⚠ No se encontró archivo de productos. Empezando con inventario vacío.")
        return []
    except json.JSONDecodeError:
        print("⚠ El archivo de productos está corrupto. Empezando con inventario vacío.")
        return []


def guardar_productos(productos, ruta_archivo):
    """Guarda la lista de productos en un archivo JSON.
    
    Args:
        productos: Lista de diccionarios con los productos
        ruta_archivo: Path al archivo JSON
    """
    with open(ruta_archivo, "w") as archivo:
        json.dump(productos, archivo, indent=4, ensure_ascii=False)


def cargar_ventas(ruta_archivo):
    """Carga el historial de ventas desde un archivo JSON.
    
    Args:
        ruta_archivo: Path al archivo JSON
    
    Returns:
        Lista de diccionarios con las ventas. Lista vacía si el archivo no existe.
    """
    try:
        with open(ruta_archivo, "r") as archivo:
            return json.load(archivo)
    except FileNotFoundError:
        print("⚠ No se encontró archivo de ventas. Empezando con historial vacío.")
        return []
    except json.JSONDecodeError:
        print("⚠ El archivo de ventas está corrupto. Empezando con historial vacío.")
        return []


def guardar_ventas(ventas, ruta_archivo):
    """Guarda el historial de ventas en un archivo JSON.
    
    Args:
        ventas: Lista de diccionarios con las ventas
        ruta_archivo: Path al archivo JSON
    """
    with open(ruta_archivo, "w") as archivo:
        json.dump(ventas, archivo, indent=4, ensure_ascii=False)