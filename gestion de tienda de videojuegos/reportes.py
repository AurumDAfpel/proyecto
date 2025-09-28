from datos import productos, inventario, historial_ventas, generos, clientes_vip, clientes, plataformas, empleados_activos, empleados

def reporte_stock_bajo():
    print("\n--- Productos con Stock Bajo (<5) ---")
    for prod in productos:
        stock = inventario.get(prod[0], 0)
        if stock < 5:
            print(f"{prod[1]} | Stock: {stock}")

def reporte_ventas_por_genero():
    conteo = {g: 0 for g in generos}
    for v in historial_ventas:
        prod = next((p for p in productos if p[0] == v[2]), None)
        if prod:
            conteo[prod[3]] += v[3]
    print("\n--- Ventas por Género ---")
    for genero, cantidad in conteo.items():
        print(f"{genero}: {cantidad} unidades")

def reporte_clientes_vip():
    print("\n--- Clientes VIP ---")
    for cid in clientes_vip:
        print(f"ID: {cid} | Nombre: {clientes[cid]['nombre']}")

def reporte_ventas_por_plataforma():
    conteo = {p: 0 for p in plataformas}
    for v in historial_ventas:
        prod = next((p for p in productos if p[0] == v[2]), None)
        if prod:
            conteo[prod[2]] += v[3]
    print("\n--- Ventas por Plataforma ---")
    for plataforma, cantidad in conteo.items():
        print(f"{plataforma}: {cantidad} unidades")

def reporte_ingresos_totales():
    total = sum(v[4] for v in historial_ventas)
    print(f"\n--- Ingresos Totales: ${total:.2f} ---")

def reporte_empleados_activos():
    print("\n--- Empleados Activos ---")
    for eid in empleados_activos:
        print(f"ID: {eid} | Nombre: {empleados[eid]['nombre']}")