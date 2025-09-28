import libreria

def main():
    libros = []
    while True:
        libreria.menu()
        opcion = input("Seleccione una opción (1-5): ")
        libreria.limpiar_pantalla()
        if opcion == '1':
            libreria.agregar_libro(libros)
        elif opcion == '2':
            libreria.mostrar_libros(libros)
        elif opcion == '3':
            libreria.mostrar_estadisticas(libros)
        elif opcion == '4':
            libreria.eliminar_libro(libros)
        elif opcion == '5':
            libreria.marcar_como_leido(libros)
        elif opcion == '6':
            print("Saliendo del programa.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")
        input("\nPresione Enter para continuar...")

if __name__ == "__main__":
    main()