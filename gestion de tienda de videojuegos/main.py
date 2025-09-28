from productos import *
from clientes import *
from empleados import *
from ventas import *
from reportes import *

def menu():
    while True:
        print("\n--- GESTIÓN TIENDA DE VIDEOJUEGOS ---")
        print("1. Productos")
        print("2. Clientes")
        print("3. Empleados")
        print("4. Ventas")
        print("5. Reportes")
        print("0. Salir")
        opcion = input("Seleccione una opción: ")
        match opcion:
            case "1": 
                print(menu_productos())
            case "2": 
                print(menu_clientes())
            case "3": 
                menu_empleados()
            case "4":
                menu_ventas()
            case "5": 
                menu_reportes()
            case "0":
                print("¡Hasta luego!")
                break
            case _: print("Opción inválida.")

from productos import *
from clientes import *
from empleados import *
from ventas import *
from reportes import *

def menu():
    while True:
        print("\n--- GESTIÓN TIENDA DE VIDEOJUEGOS ---")
        print("1. Productos")
        print("2. Clientes")
        print("3. Empleados")
        print("4. Ventas")
        print("5. Reportes")
        print("0. Salir")
        opcion = input("Seleccione una opción: ")
        match opcion:
            case "1": menu_productos()
            case "2": menu_clientes()
            case "3": menu_empleados()
            case "4": menu_ventas()
            case "5": menu_reportes()
            case "0":
                print("¡Hasta luego!")
                break
            case _: print("Opción inválida.")

def menu_productos():
    while True:
        print("\n--- Gestión de Productos ---")
        print("1. Listar productos")
        print("2. Buscar producto")
        print("3. Agregar producto")
        print("4. Actualizar stock")
        print("5. Eliminar producto")
        print("0. Volver")
        op = input("Opción: ")
        match op:
            case "1":
                listar_productos()
            case "2":
                nombre = input("Nombre a buscar: ")
                prod = buscar_producto_por_nombre(nombre)
                print(prod if prod else "No encontrado.")
            case "3":
                try:
                    id = int(input("ID: "))
                    nombre = input("Nombre: ")
                    plataforma = input("Plataforma: ")
                    genero = input("Género: ")
                    precio = float(input("Precio: "))
                    stock = int(input("Stock inicial: "))
                    agregar_producto(id, nombre, plataforma, genero, precio, stock)
                except Exception:
                    print("Datos inválidos.")
            case "4":
                try:
                    id = int(input("ID producto: "))
                    cantidad = int(input("Cantidad a agregar/quitar: "))
                    actualizar_stock(id, cantidad)
                except Exception:
                    print("Datos inválidos.")
            case "5":
                try:
                    id = int(input("ID producto: "))
                    eliminar_producto(id)
                except Exception:
                    print("Datos inválidos.")
            case "0":
                break
            case _: print("Opción inválida.")

def menu_clientes():
    while True:
        print("\n--- Gestión de Clientes ---")
        print("1. Listar clientes")
        print("2. Agregar cliente")
        print("3. Eliminar cliente")
        print("4. Historial de cliente")
        print("0. Volver")
        op = input("Opción: ")
        match op:
            case "1":
                listar_clientes()
            case "2":
                try:
                    id = int(input("ID: "))
                    nombre = input("Nombre: ")
                    vip = input("¿VIP? (s/n): ").lower() == "s"
                    agregar_cliente(id, nombre, vip)
                except Exception:
                    print("Datos inválidos.")
            case "3":
                try:
                    id = int(input("ID cliente: "))
                    eliminar_cliente(id)
                except Exception:
                    print("Datos inválidos.")
            case "4":
                try:
                    id = int(input("ID cliente: "))
                    historial_cliente(id)
                except Exception:
                    print("Datos inválidos.")
            case "0":
                break
            case _: print("Opción inválida.")

def menu_empleados():
    while True:
        print("\n--- Gestión de Empleados ---")
        print("1. Listar empleados")
        print("2. Agregar empleado")
        print("3. Desactivar empleado")
        print("0. Volver")
        op = input("Opción: ")
        match op:
            case "1":
                listar_empleados()
            case "2":
                try:
                    id = int(input("ID: "))
                    nombre = input("Nombre: ")
                    agregar_empleado(id, nombre)
                except Exception:
                    print("Datos inválidos.")
            case "3":
                try:
                    id = int(input("ID empleado: "))
                    desactivar_empleado(id)
                except Exception:
                    print("Datos inválidos.")
            case "0":
                break
            case _: print("Opción inválida.")

def menu_ventas():
    while True:
        print("\n--- Gestión de Ventas ---")
        print("1. Realizar venta")
        print("2. Listar ventas")
        print("0. Volver")
        op = input("Opción: ")
        match op:
            case "1":
                try:
                    id_cliente = int(input("ID cliente: "))
                    id_producto = int(input("ID producto: "))
                    cantidad = int(input("Cantidad: "))
                    id_empleado = int(input("ID empleado: "))
                    realizar_venta(id_cliente, id_producto, cantidad, id_empleado)
                except Exception:
                    print("Datos inválidos.")
            case "2":
                listar_ventas()
            case "0":
                break
            case _: print("Opción inválida.")

def menu_reportes():
    while True:
        print("\n--- Reportes Analíticos ---")
        print("1. Stock bajo")
        print("2. Ventas por género")
        print("3. Clientes VIP")
        print("4. Ventas por plataforma")
        print("5. Ingresos totales")
        print("6. Empleados activos")
        print("0. Volver")
        op = input("Opción: ")
        match op:
            case "1": reporte_stock_bajo()
            case "2": reporte_ventas_por_genero()
            case "3": reporte_clientes_vip()
            case "4": reporte_ventas_por_plataforma()
            case "5": reporte_ingresos_totales()
            case "6": reporte_empleados_activos()
            case "0": break
            case _: print("Opción inválida.")


if __name__ == "__main__":
    menu()