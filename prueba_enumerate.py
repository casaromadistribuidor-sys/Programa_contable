productos = ["Ajo", "Canela", "Tomillo", "Orégano"]

print("--- Usando enumerate normal ---")
for i, producto in enumerate(productos):
    print(f"Posición {i}: {producto}")

print("\n--- Usando enumerate con start=1 ---")
for i, producto in enumerate(productos, start=1):
    print(f"Producto #{i}: {producto}")