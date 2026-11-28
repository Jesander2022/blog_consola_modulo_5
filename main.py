from blog.datos import posts
from blog.menu import mostrar_menu
from blog.operaciones import listar_posts, buscar_por_titulo, filtrar_por_tag
from blog.validaciones import validar_posts

if __name__ == "__main__":
    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            listar_posts(posts)

        elif opcion == 2:
            termino = input("Buscar por título: ").strip()

            if not termino:
                print("La búsqueda no puede estar vacía.")
            else:
                resultados = buscar_por_titulo(posts, termino)

                if resultados:
                    listar_posts(resultados)
                else:
                    print("No se encontraron posts con ese título.")

        elif opcion == 3:
            tag = input("Ingresá un tag: ").strip()

            if not tag:
                print("El tag no puede estar vacío.")
            else:
                resultados = filtrar_por_tag(posts, tag)

                if resultados:
                    listar_posts(resultados)
                else:
                    print("No se encontraron posts con ese tag.")

        elif opcion == 4:
            validar_posts(posts)

        elif opcion == 5:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break

        elif opcion is not None:
            print("Opción inválida. Elegí un número del 1 al 5.")