# Sistema de Gestión de Ventas - Casaroma Condimentos

Sistema profesional de gestión de ventas para tienda de especias y condimentos.

## 🚀 Características

- ✅ Gestión completa de inventario (agregar, buscar, actualizar, eliminar)
- ✅ Registro de ventas con cálculo automático de IVA y descuentos
- ✅ Persistencia de datos en archivos JSON
- ✅ Reportes y estadísticas detalladas
- ✅ Validación robusta de entradas
- ✅ Manejo profesional de errores
- ✅ Código modular y mantenible

## 📁 Estructura del Proyecto

SistemaVentas/
├── main.py # Programa principal
├── constantes.py # Constantes globales
├── utilidades/
│ ├── validaciones.py # Funciones de validación
│ └── archivos.py # Manejo de archivos JSON
├── servicios/
│ ├── inventario.py # Lógica de inventario
│ └── ventas.py # Lógica de ventas
└── datos/
├── productos.json # Inventario persistente
└── ventas.json # Historial de ventas


## 🔧 Requisitos

- Python 3.10 o superior
- Sistema operativo: Linux, macOS o Windows

## 📖 Uso

1. Ejecuta el programa:
   ```bash
   python3 main.py

2. Navega por el menú principal:
    1. Gestión de Inventario: Administrar productos
    2. Registrar Venta: Procesar ventas con descuentos
    3. Reportes y Estadísticas: Analizar el negocio
    4. Salir: Cerrar el sistema

## 📊 Reportes Disponibles

- Estadísticas generales (total vendido, promedio, venta más alta/baja)
- Productos más vendidos
- Ventas por categoría
- Productos sin stock

## 🛠️ Configuración

- Edita constantes.py para personalizar:
- NOMBRE_EMPRESA: Nombre de tu empresa
- IVA_TASA: Tasa de IVA (por defecto 21%)
- DESCUENTO_MAXIMO: Descuento máximo permitido (30%)

## 📝 Licencia

- Proyecto educativo desarrollado como parte del Curso de Python.