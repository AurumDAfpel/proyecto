import datetime

productos = [
    (1, "The Legend of Zelda: Breath of the Wild", "Switch", "Aventura", 59.99),
    (2, "God of War", "PS5", "Acción", 49.99),
    (3, "Halo Infinite", "Xbox", "Shooter", 39.99),
    (4, "Minecraft", "PC", "Sandbox", 29.99),
    (5, "Elden Ring", "PS5", "RPG", 69.99)
]

inventario = {1: 10, 2: 5, 3: 8, 4: 15, 5: 6}

clientes = {
    100: {"nombre": "Ana", "vip": True, "historial": []},
    101: {"nombre": "Luis", "vip": False, "historial": []}
}

empleados = {
    1: {"nombre": "Carlos", "activo": True},
    2: {"nombre": "Marta", "activo": True}
}

historial_ventas = []

empleados_activos = [eid for eid, e in empleados.items() if e["activo"]]

plataformas = set([p[2] for p in productos])
generos = set([p[3] for p in productos])
clientes_vip = set([cid for cid, c in clientes.items() if c["vip"]])

configuracion = {
    "descuento_vip": 0.10,
    "iva": 0.21
}