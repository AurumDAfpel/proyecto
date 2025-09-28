import os

class Videojuego:
    def __init__(self, nombre, genero):
        self.nombre = nombre
        self.genero = genero
        self.completado = False

    def __str__(self):
        estado = "Completado" if self.completado else "Pendiente"
        return f"{self.nombre} ({self.genero}) - {estado}"

class ColeccionVideojuegos:
    def __init__(self):
        self.juegos = []

    def agregar_juego(self, nombre, genero):
        self.juegos.append(Videojuego(nombre, genero))

    def mostrar_coleccion(self):
        if not self.juegos:
            print("No hay juegos en la colección.")
        else:
            for idx, juego in enumerate(self.juegos, 1):
                print(f"{idx}. {juego}")

    def marcar_completado(self, indice):
        if 0 <= indice < len(self.juegos):
            self.juegos[indice].completado = True
            print(f"Juego '{self.juegos[indice].nombre}' marcado como completado.")
        else:
            print("Índice inválido.")

    def estadisticas(self):
        total = len(self.juegos)
        completados = sum(j.completado for j in self.juegos)
        print(f"Total de juegos: {total}")
        print(f"Juegos completados: {completados}")

def menu():
    print("\n--- Colección de Videojuegos ---")
    print("1. Agregar juego")
    print("2. Ver colección")
    print("3. Marcar juego como completado")
    print("4. Ver estadísticas")
    print("5. Salir")

def main():
    coleccion = ColeccionVideojuegos()
    while True:
        menu()
        opcion = input("Seleccione una opción: ")
        if opcion == "1":
            nombre = input("Nombre del juego: ")
            genero = input("Género: ")
            coleccion.agregar_juego(nombre, genero)
            print("Juego agregado.")
        elif opcion == "2":
            coleccion.mostrar_coleccion()
        elif opcion == "3":
            coleccion.mostrar_coleccion()
            try:
                idx = int(input("Ingrese el número del juego a marcar como completado: ")) - 1
                coleccion.marcar_completado(idx)
            except ValueError:
                print("Entrada inválida.")
        elif opcion == "4":
            coleccion.estadisticas()
        elif opcion == "5":
            print("¡Hasta luego!")
            os._exit(0)
        else:
            print("Opción no válida.")

if __name__ == "__main__":
    main()