
import os

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


def menu():
    print("\n--- Menú de Opciones ---")
    print("1. Agregar libro")
    print("2. Mostrar libros")
    print("3. mostrar estadisticas")
    print("4. Eliminar libro")
    print("5. Marcar libro como leído")
    print("6. Salir")

def agregar_libro(libros):
    titulo = input("Ingrese el título del libro: ")
    autor = input("Ingrese el autor del libro: ")
    año = input("Ingrese el año de publicación: ")
    libro = {'titulo': titulo, 'autor': autor, 'año': año}
    libros.append(libro)        

def mostrar_libros(libros):
    if not libros:
        print("No hay libros en la librería.")
        return
    print("\n--- Libros en la Librería ---")
    for idx, libro in enumerate(libros, start=1):
        print(f"{idx}. {libro['titulo']} de {libro['autor']}")

def mostrar_estadisticas(libros):
    total_libros = len(libros)
    autores = set(libro['autor'] for libro in libros)
    total_autores = len(autores)
    print(f"\nTotal de libros: {total_libros}")
    print(f"Total de autores únicos: {total_autores}")
    if autores:
        print("Autores:")
        for autor in autores:
            print(f"- {autor}")

def eliminar_libro(libros):                                 
    titulo = input("Ingrese el título del libro a eliminar: ")
    for libro in libros:
        if libro['titulo'].lower() == titulo.lower():
            libros.remove(libro)
            print(f'Libro "{titulo}" eliminado.')
            return
    print("Libro no encontrado.")

def marcar_como_leido(libros):
    titulo = input("Ingrese el título del libro que ha leído: ")
    for libro in libros:
        if libro['titulo'].lower() == titulo.lower():
            libro['leido'] = True
            print(f'Libro "{titulo}" marcado como leído.')
            return
    print("Libro no encontrado.")

def main(): 
    libros = []
    while True:
        menu()
        opcion = input("Seleccione una opción (1-5): ")
        if opcion == '1':
            agregar_libro(libros)
        elif opcion == '2':
            mostrar_libros(libros)
        elif opcion == '3':
            mostrar_estadisticas(libros)
        elif opcion == '4':
            eliminar_libro(libros)
        elif opcion == '5':
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")

if __name__ == "__main__":
    main()