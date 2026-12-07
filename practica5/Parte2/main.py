from library import library


def mostrar_menu() -> None:
    """Muestra las opciones del menú."""
    print("\n1. Añadir libro")
    print("2. Eliminar libro")
    print("3. Registrar usuario")
    print("4. Realizar préstamo")
    print("5. Realizar devolución")
    print("6. Mostrar todos los libros")
    print("0. Salir")


def main() -> None:
    """Ejecuta el menú interactivo de la biblioteca."""
    biblioteca = Biblioteca()

    while True:
        mostrar_menu()
        opcion = input("Opción: ").strip()

        if opcion == "1":
            titulo = input("Título: ").strip()
            autor = input("Autor: ").strip()
            libro = biblioteca.agregar_libro(titulo, autor)
            print("Añadido:", libro)
        elif opcion == "2":
            isbn = input("ISBN: ").strip()
            print("Eliminado." if biblioteca.eliminar_libro(isbn) else "No encontrado.")
        elif opcion == "3":
            nombre = input("Nombre usuario: ").strip()
            usuario = biblioteca.registrar_usuario(nombre)
            print("Registrado:", usuario)
        elif opcion == "4":
            id_usuario = input("ID usuario: ").strip()
            isbn = input("ISBN libro: ").strip()
            print("Préstamo realizado." if biblioteca.prestar_libro(id_usuario, isbn) else "No disponible.")
        elif opcion == "5":
            id_usuario = input("ID usuario: ").strip()
            isbn = input("ISBN libro: ").strip()
            print("Devolución realizada." if biblioteca.devolver_libro(id_usuario, isbn) else "No se pudo devolver.")
        elif opcion == "6":
            for libro in biblioteca.libros.values():
                print(libro)
        elif opcion == "0":
            break


if __name__ == "__main__":
    main()