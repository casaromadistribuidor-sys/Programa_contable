import os # módulo para verificar si un archivo existe

RUTA = "productos.txt"

def cargar_productos():
	if not os.path.exists(RUTA):
		return [] # archivo no existe
	productos = []
	with open(RUTA, "r") as f:
		for linea in f:
			linea = linea.strip()
			if not linea:
				continue
			partes = linea.split(",")
			if len(partes) != 3: # saltar lineas corruptas
				continue
			productos.append({
				"nombre": partes[0],
				"precio": float(partes[1]),
				"stock": int(partes[2])
			})
	return productos

def guardar_producto(nombre, precio, stock):
	with open(RUTA, "a") as f:
		f.write(f"{nombre},{precio},{stock}\n")

def pedir_cantidad_productos():
	while True:
		try:
			cantidad = int(input(f"¿Cuántos productos desea registrar? "))
			if cantidad <= 0:
				print("⚠️ Debe ser un numero mayor a cero")
				continue
			return cantidad
		except ValueError:
			print("❌Debe ingresar un número entero")

def pedir_precio(nombre):
	while True:
		try:
			precio = float(input(f"Ingrese el precio de {nombre}: "))
			if precio < 0:
				print("⚠️ Debe ser un número positivo")
				continue
			return precio
		except ValueError:
			print("❌ Debe ingresar un precio válido")

def pedir_stock(nombre):
	while True:
		try:
			stock = int(input(f"¿Cuántas unidades de {nombre} hay? "))
			if stock < 0:
				print("⚠️ No se aceptan negativos en el inventario")
				continue
			return stock
		except ValueError:
			print("❌ Debe ingresar un número entero")

def pedir_datos_producto():
	nombre = input("Ingrese el nombre del producto: ")
	precio = pedir_precio(nombre)
	stock = pedir_stock(nombre)

	return {
		"nombre": nombre,
		"precio": precio,
		"stock": stock
	}

def analizar_stock(nombre, stock):
	# muestra alertas en caso esté agotado el producto o haya pocas unidades
	if stock <= 0:
	    return f"⚠️ producto agotado. No quedan unidades de {nombre}"
	elif stock <= 5:
	    return f"⚠️ Producto {nombre} con pocas unidades. El stock minimo deben ser 5 unidades"
	else:
	    return f"✅ Stock suficiente {stock} unidades de {nombre}"

def mostrar_reporte(productos, total):
	# imprime el reporte de los productos recorriendo la lista de productos
	print("\n---REPORTE FINAL---")

	for prod in productos:
		print(f"{prod['nombre']}: ${(prod['precio'] * prod['stock']):,.2f} ({prod['stock']} unidades)\n")
	print(f"Valor total del inventario es: ${total:,.2f}\n")

def mostrar_productos(productos):
	for p in productos:
		valor = p["precio"]*p["stock"]
		print(f"{p['nombre']}: ${valor:,.2f} {p['stock']} unidades")

# programa principal

productos_existentes = cargar_productos()
print(f"Productos cargados: {len(productos_existentes)}")

cantidad_productos = pedir_cantidad_productos()
total_inventario = 0

for i in range(cantidad_productos):

	datos =	pedir_datos_producto()

	valor = datos["precio"] * datos["stock"]

	total_inventario += valor

	print(analizar_stock(datos["nombre"], datos["stock"]))
	print(f"Valor actual del inventario : ${valor:,.2f}\n")

	guardar_producto(datos["nombre"], datos["precio"], datos["stock"])


mostrar_reporte(cargar_productos(), total_inventario)

todos = cargar_productos()
mostrar_reporte(todos, total_inventario)

