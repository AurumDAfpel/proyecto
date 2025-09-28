from datos import productos, inventario, plataformas, generos

def listar_productos():
    print("\n--- Inventario de Productos ---")
    for i, prod in enumerate(productos, 1):
        stock = inventario.get(prod[0], 0)
        print(f"{i}. {prod[1]} | Plataforma: {prod[2]} | Género: {prod[3]} | Precio: ${prod[4]:.2f} | Stock: {stock}")

def buscar_producto_por_nombre(nombre):
    for prod in productos:
        if nombre.lower() in prod[1].lower():
            return prod
    return None

def agregar_producto(id, nombre, plataforma, genero, precio, stock):
    productos.append((id, nombre, plataforma, genero, precio))
    inventario[id] = stock
    plataformas.add(plataforma)
    generos.add(genero)
    print(f"Producto '{nombre}' agregado correctamente.")

def actualizar_stock(id_producto, cantidad):
    if id_producto in inventario:
        inventario[id_producto] += cantidad
        print(f"Stock actualizado. Nuevo stock: {inventario[id_producto]}")
    else:
        print("Producto no encontrado.")

def eliminar_producto(id_producto):
    global productos
    productos = [p for p in productos if p[0] != id_producto]
    inventario.pop(id_producto, None)
    print("Producto eliminado.")