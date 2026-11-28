from blog.datos import cargar_posts, estados_post, guardar_posts
from blog.menu import mostrar_menu
from blog.modelos import Autor, Blog, Post
from blog.validaciones import validar_posts


def crear_nuevo_post(blog):
    print("\n--- CREAR NUEVO POST ---")

    titulo = input("Título: ").strip()
    contenido = input("Contenido: ").strip()
    nombre_autor = input("Nombre del autor: ").strip()
    bio = input("Bio del autor: ").strip()
    especialidad = input("Especialidad del autor: ").strip()
    redes_entrada = input("Redes sociales, separadas por coma: ").strip()
    tags_entrada = input("Tags, separados por coma: ").strip()
    estado = input("Estado (borrador, publicado o archivado): ").strip().lower()

    if not titulo or not contenido or not nombre_autor or not bio or not especialidad:
        print("Error: los campos principales no pueden estar vacíos.")
        return

    tags = [tag.strip() for tag in tags_entrada.split(",") if tag.strip()]
    redes_sociales = [
        red.strip() for red in redes_entrada.split(",") if red.strip()
    ]

    if not tags:
        print("Error: debés ingresar al menos un tag.")
        return

    if estado not in estados_post:
        print("Error: el estado ingresado no es válido.")
        return

    autor = Autor(nombre_autor, bio, especialidad, redes_sociales)

    nuevo_post = Post(
        blog.siguiente_id(),
        titulo,
        contenido,
        autor,
        tags,
        estado
    )

    blog.agregar_post(nuevo_post)
    print("Post creado correctamente.")


if __name__ == "__main__":
    posts_cargados = cargar_posts()
    blog = Blog(posts_cargados)

    while True:
        opcion = mostrar_menu()

        if opcion == 1:
            blog.listar_posts()

        elif opcion == 2:
            termino = input("Buscar por título: ").strip()

            if not termino:
                print("La búsqueda no puede estar vacía.")
            else:
                resultados = blog.buscar_por_titulo(termino)
                blog.listar_posts(resultados)

        elif opcion == 3:
            tag = input("Ingresá un tag: ").strip()

            if not tag:
                print("El tag no puede estar vacío.")
            else:
                resultados = blog.filtrar_por_tag(tag)
                blog.listar_posts(resultados)

        elif opcion == 4:
            crear_nuevo_post(blog)

        elif opcion == 5:
            validar_posts(blog.posts)

        elif opcion == 6:
            guardar_posts(blog)

        elif opcion == 7:
            print("Gracias por usar el sistema del blog. ¡Hasta luego!")
            break

        elif opcion is not None:
            print("Opción inválida. Elegí un número del 1 al 7.")