import datetime
from datos import clientes, inventario, productos, historial_ventas, configuracion

def realizar_venta(id_cliente, id_producto, cantidad, id_empleado):
    if id_cliente not in clientes:
        print("Cliente no encontrado.")
        return
    if id_producto not in inventario or inventario[id_producto] < cantidad:
        print("Stock insuficiente.")
        return
    prod = next((p for p in productos if p[0] == id_producto), None)
    if not prod:
        print("Producto no encontrado.")
        return
    precio_unitario = prod[4]
    subtotal = precio_unitario * cantidad
    descuento = subtotal * configuracion["descuento_vip"] if clientes[id_cliente]["vip"] else 0
    total = (subtotal - descuento) * (1 + configuracion["iva"])
    inventario[id_producto] -= cantidad
    fecha = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    transaccion = (fecha, id_cliente, id_producto, cantidad, total, id_empleado)
    historial_ventas.append(transaccion)
    clientes[id_cliente]["historial"].append(transaccion)
    print(f"Venta realizada. Total: ${total:.2f}")

def listar_ventas():
    print("\n--- Historial de Ventas ---")
    for i, v in enumerate(historial_ventas, 1):
        print(f"{i}. Fecha: {v[0]}, Cliente: {v[1]}, Producto: {v[2]}, Cantidad: {v[3]}, Total: ${v[4]:.2f}, Empleado: {v[5]}")