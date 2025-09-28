from datos import clientes, clientes_vip

def listar_clientes():
    print("\n--- Lista de Clientes ---")
    for cid, c in clientes.items():
        tipo = "VIP" if c["vip"] else "Regular"
        print(f"ID: {cid} | Nombre: {c['nombre']} | Tipo: {tipo}")

def agregar_cliente(id_cliente, nombre, vip=False):
    clientes[id_cliente] = {"nombre": nombre, "vip": vip, "historial": []}
    if vip:
        clientes_vip.add(id_cliente)
    print(f"Cliente '{nombre}' agregado correctamente.")

def eliminar_cliente(id_cliente):
    clientes.pop(id_cliente, None)
    clientes_vip.discard(id_cliente)
    print("Cliente eliminado.")

def historial_cliente(id_cliente):
    if id_cliente in clientes:
        print(f"\nHistorial de {clientes[id_cliente]['nombre']}:")
        for t in clientes[id_cliente]["historial"]:
            print(t)
    else:
        print("Cliente no encontrado.")