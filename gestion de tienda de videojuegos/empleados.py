from datos import empleados, empleados_activos

def listar_empleados():
    print("\n--- Lista de Empleados ---")
    for eid, e in empleados.items():
        estado = "Activo" if e["activo"] else "Inactivo"
        print(f"ID: {eid} | Nombre: {e['nombre']} | Estado: {estado}")

def agregar_empleado(id_empleado, nombre):
    empleados[id_empleado] = {"nombre": nombre, "activo": True}
    empleados_activos.append(id_empleado)
    print(f"Empleado '{nombre}' agregado correctamente.")

def desactivar_empleado(id_empleado):
    if id_empleado in empleados:
        empleados[id_empleado]["activo"] = False
        if id_empleado in empleados_activos:
            empleados_activos.remove(id_empleado)
        print("Empleado desactivado.")
    else:
        print("Empleado no encontrado.")