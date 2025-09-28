usuarios = {}  
libros = {}    
generos = set()  


def registrar_usuario(cedula, nombre, generos_fav):
    if cedula in usuarios:
        print("Usuario ya registrado.")
        return
    usuarios[cedula] = {
        "nombre": nombre,
        "generos_favoritos": set(generos_fav),
        "historial": []
    }
    generos.update(generos_fav)
    print(f"Usuario {nombre} registrado.")

def agregar_libro(codigo, titulo, autor, genero):
    if codigo in libros:
        print("Código de libro ya existe.")
        return
    libros[codigo] = {
        "titulo": titulo,
        "autor": autor,
        "genero": genero,
        "disponible": True
    }
    generos.add(genero)
    print(f"Libro '{titulo}' agregado.")

def prestar_libro(cedula, codigo):
    if cedula not in usuarios:
        print("Usuario no encontrado.")
        return
    if codigo not in libros:
        print("Libro no encontrado.")
        return
    if not libros[codigo]["disponible"]:
        print("Libro no disponible.")
        return
    libros[codigo]["disponible"] = False
    usuarios[cedula]["historial"].append({"codigo": codigo, "accion": "prestamo"})
    print(f"Libro '{libros[codigo]['titulo']}' prestado a {usuarios[cedula]['nombre']}.")

def devolver_libro(cedula, codigo):
    if cedula not in usuarios or codigo not in libros:
        print("Datos incorrectos.")
        return
    libros[codigo]["disponible"] = True
    usuarios[cedula]["historial"].append({"codigo": codigo, "accion": "devolucion"})
    print(f"Libro '{libros[codigo]['titulo']}' devuelto por {usuarios[cedula]['nombre']}.")

def recomendar_libros(cedula):
    if cedula not in usuarios:
        print("Usuario no encontrado.")
        return
    favoritos = usuarios[cedula]["generos_favoritos"]
    recomendaciones = [
        libro for libro in libros.values()
        if libro["disponible"] and libro["genero"] in favoritos
    ]
    print("Recomendaciones:")
    for libro in recomendaciones:
        print(f"- {libro['titulo']} ({libro['genero']})")

def analisis_usuarios():
    cedulas = list(usuarios.keys())
    if len(cedulas) < 2:
        print("No hay suficientes usuarios para análisis.")
        return
    for i in range(len(cedulas)):
        for j in range(i+1, len(cedulas)):
            u1, u2 = cedulas[i], cedulas[j]
            g1 = usuarios[u1]["generos_favoritos"]
            g2 = usuarios[u2]["generos_favoritos"]
            interseccion = g1 & g2
            diferencia_sim = g1 ^ g2
            print(f"Usuarios: {usuarios[u1]['nombre']} y {usuarios[u2]['nombre']}")
            print(f"  Géneros en común: {interseccion}")
            print(f"  Géneros únicos: {diferencia_sim}")
            if g1 <= g2:
                print(f"  {usuarios[u1]['nombre']} tiene preferencias incluidas en {usuarios[u2]['nombre']}")
            elif g2 <= g1:
                print(f"  {usuarios[u2]['nombre']} tiene preferencias incluidas en {usuarios[u1]['nombre']}")
    total_prestamos = sum(len(u["historial"])//2 for u in usuarios.values())
    print(f"Total de préstamos realizados: {total_prestamos}")

if __name__ == "__main__":
    registrar_usuario("123", "Ana", ["Fantasía", "Ciencia Ficción"])
    registrar_usuario("456", "Luis", ["Fantasía", "Terror"])
    agregar_libro(1, "El Hobbit", "Tolkien", "Fantasía")
    agregar_libro(2, "Dune", "Herbert", "Ciencia Ficción")
    agregar_libro(3, "It", "Stephen King", "Terror")
    prestar_libro("123", 1)
    prestar_libro("456", 3)
    devolver_libro("123", 1)
    recomendar_libros("123")
    analisis_usuarios()