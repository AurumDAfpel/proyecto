
materias_disponibles = {"Matemáticas", "Física", "Química", "Historia", "Lengua"}

estudiantes = {}

def registrar_estudiante(id_estudiante, nombre):
    if id_estudiante in estudiantes:
        print("El estudiante ya existe.")
        return
    estudiantes[id_estudiante] = {
        "nombre": nombre,
        "materias": set(),
        "calificaciones": {}
    }
    print(f"Estudiante {nombre} registrado.")

def agregar_materia_disponible(materia):
    materias_disponibles.add(materia)
    print(f"Materia '{materia}' agregada.")

def inscribir_estudiante_materia(id_estudiante, materia):
    if id_estudiante not in estudiantes:
        print("Estudiante no encontrado.")
        return
    if materia not in materias_disponibles:
        print("Materia no disponible.")
        return
    estudiantes[id_estudiante]["materias"].add(materia)
    estudiantes[id_estudiante]["calificaciones"].setdefault(materia, [])
    print(f"Estudiante inscrito en {materia}.")

def registrar_calificacion(id_estudiante, materia, nota):
    if id_estudiante not in estudiantes:
        print("Estudiante no encontrado.")
        return
    if materia not in estudiantes[id_estudiante]["materias"]:
        print("El estudiante no está inscrito en esta materia.")
        return
    estudiantes[id_estudiante]["calificaciones"].setdefault(materia, []).append(float(nota))
    print(f"Calificación {nota} registrada en {materia}.")

def materias_comunes(id1, id2):
    if id1 not in estudiantes or id2 not in estudiantes:
        print("Uno o ambos estudiantes no existen.")
        return set()
    comunes = estudiantes[id1]["materias"] & estudiantes[id2]["materias"]
    print(f"Materias comunes: {comunes}")
    return comunes

def generar_reporte(id_estudiante):
    if id_estudiante not in estudiantes:
        print("Estudiante no encontrado.")
        return
    datos = estudiantes[id_estudiante]
    print(f"Reporte académico de {datos['nombre']}:")
    for materia in datos["materias"]:
        notas = datos["calificaciones"].get(materia, [])
        if notas:
            promedio = sum(notas) / len(notas)
            print(f"  {materia}: Notas={notas}, Promedio={promedio:.2f}")
        else:
            print(f"  {materia}: Sin calificaciones.")

if __name__ == "__main__":
    registrar_estudiante("001", "Ana")
    registrar_estudiante("002", "Luis")
    agregar_materia_disponible("Inglés")
    inscribir_estudiante_materia("001", "Matemáticas")
    inscribir_estudiante_materia("001", "Física")
    inscribir_estudiante_materia("002", "Matemáticas")
    registrar_calificacion("001", "Matemáticas", 8.5)
    registrar_calificacion("001", "Matemáticas", 9.0)
    registrar_calificacion("002", "Matemáticas", 7.0)
    materias_comunes("001", "002")
    generar_reporte("001")
    generar_reporte("002")