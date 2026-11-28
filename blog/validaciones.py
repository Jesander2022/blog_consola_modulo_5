
# se cambian de diccionario a objetos
# post.get("titulo")  # Antes: diccionario
# post.titulo         # Ahora: objeto Post

from blog.datos import estados_post
from blog.modelos import Autor, Post


def validar_post(post):
    if not isinstance(post, Post):
        return False, "el post no es un objeto Post"

    if not isinstance(post.titulo, str) or not post.titulo.strip():
        return False, "el título está vacío o no es texto"

    if not isinstance(post.contenido, str) or not post.contenido.strip():
        return False, "el contenido está vacío o no es texto"

    if not isinstance(post.autor, Autor):
        return False, "el autor no es un objeto Autor"

    if not isinstance(post.autor.nombre, str) or not post.autor.nombre.strip():
        return False, "el autor no tiene nombre"

    if not isinstance(post.tags, list):
        return False, "los tags no son una lista"

    if post.estado not in estados_post:
        return False, "el estado no es válido"

    return True, "válido"


def validar_posts(lista):
    print("\nResultado de la validación:")

    for post in lista:
        valido, mensaje = validar_post(post)

        if valido:
            print(f"Post {post.id}: válido")
        else:
            print(f"Post {post.id}: error - {mensaje}")