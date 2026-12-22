# Configuración de la empresa
NOMBRE_EMPRESA = "Casaroma condimentos"
VERSION = "1.0"

# Configuración de impuestos y descuentos
IVA_TASA = 0.21  # 21%
DESCUENTO_MAXIMO = 0.10  # 10%

# Rutas de archivos
from pathlib import Path
CARPETA_DATOS = Path("datos")
RUTA_PRODUCTOS = CARPETA_DATOS / "productos.json"
RUTA_VENTAS = CARPETA_DATOS / "ventas.json"

# Crear carpeta de datos si no existe
CARPETA_DATOS.mkdir(parents=True, exist_ok=True)